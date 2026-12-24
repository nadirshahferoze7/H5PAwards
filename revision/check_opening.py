"""Compare every learner-facing scene against the approved layout and check HVP's saved JSON."""
from pathlib import Path
from zipfile import ZipFile
from copy import deepcopy
import sys, json, hashlib
folder = Path('dist/downloads')
name = 'content/content.json'
with ZipFile(folder/'Patient_Journey_Aligned.h5p') as base, ZipFile(folder/'Patient_Journey_Audio.h5p') as candidate:
    assert candidate.testzip() is None
    assert base.namelist()==candidate.namelist()
    for k in base.namelist():
        if k!=name:
            assert base.read(k)==candidate.read(k),k
    original=json.loads(base.read(name))
    updated=json.loads(candidate.read(name))
    print('All assets and manifest match the previous package byte-for-byte.')
    print('SHA256',hashlib.sha256(Path(candidate.filename).read_bytes()).hexdigest())
def normalize(data):
    data=deepcopy(data)
    slides=data['presentation']['slides']
    assert len(slides)==35
    guard=slides.pop(1)
    assert all(e.get('action',{}).get('library','') in ('H5P.Image 1.1','H5P.AdvancedText 1.1','') for e in guard['elements'])
    for i,slide in enumerate(slides):
        clips=[e['action']['params'] for e in slide['elements'] if e.get('action',{}).get('library','').startswith('H5P.Video ')]
        assert len(clips)==1 and clips[0]['playback']['autoplay']
        assert clips[0]['sources'][0]['path'].endswith(f'scene-{i:02d}.mp4')
        for e in slide['elements']:
            if 'goToSlide' in e:
                assert e['goToSlideType']=='specified' and e['goToSlide']!=2
                if e['goToSlide']>2: e['goToSlide']-=1
    return data
def links(data):
    return [[e['goToSlide'] for e in s['elements'] if 'goToSlide' in e] for s in data['presentation']['slides']]
assert normalize(updated)==original
assert links(original)[0]==[2]
print('34 learner scenes preserved. The first two editor slots contain just one video.')
if len(sys.argv)>1:
    saved=json.loads(Path(sys.argv[1]).read_text())
    assert links(normalize(saved))==links(original)
    print('All native links, clip assignments, autoplay and the silent slot survived saving in HVP.')
