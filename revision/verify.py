"""Check the saved H5P and its routes against the Version 5 source."""
import hashlib, json, subprocess, sys, zipfile
from pathlib import Path
from functools import lru_cache
path = Path('dist/downloads/Patient_Journey_Aligned.h5p')
story = json.JSONDecoder().raw_decode(Path('dist/act.js').read_text().split('=',1)[1])[0]
z = zipfile.ZipFile(path)
assert z.testzip() is None
assert all(k == 'h5p.json' or k.startswith('content/') for k in z.namelist())
assert json.loads(z.read('h5p.json'))['mainLibrary'] == 'H5P.CoursePresentation'
data = json.loads(z.read('content/content.json'))
slides = data['presentation']['slides']
assert len(slides) == 34 and data['override']['activeSurface'] and data['override']['hideSummarySlide']
if len(sys.argv)>1:
    slides = json.loads(Path(sys.argv[1]).read_text())['presentation']['slides']
    assert len(slides)==34
@lru_cache(None)
def routes(i):
    links=[e['goToSlide']-1 for e in slides[i]['elements'] if 'goToSlide' in e and not e['title'].startswith('Restart')]
    if i == 33:
        assert links==[0]
        return 1
    expected = [33 if k==-1 else k for _,k in story['s'][i][3]]
    assert links==expected,(i,links,expected)
    return sum(routes(k) for k in links)
assert routes(0)==576
assert routes.cache_info().currsize==34
for i,s in enumerate(slides):
    elements=s['elements']
    clips=[e['action']['params'] for e in elements if e.get('action',{}).get('library','').startswith('H5P.Video ')]
    assert len(clips)==1 and clips[0]['playback']['autoplay'] and not clips[0]['playback']['loop'], i
    assert not any('H5P.Audio' in e.get('action',{}).get('library','') for e in elements)
    if len(sys.argv)>1: continue
    for f in [clips[0]['sources'][0],clips[0]['visuals']['poster'],s['slideBackgroundSelector']['imageSlideBackground']]:
        assert 'content/'+f['path'] in z.namelist()
    clip=z.read('content/'+clips[0]['sources'][0]['path'])
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-of','json','-show_streams','-i','pipe:0'],input=clip))
    v,a=info['streams']
    assert (v['codec_name'],a['codec_name'])==('h264','aac')
    assert abs(float(v['duration'])-float(a['duration']))<.14, i
    quiet=subprocess.check_output(['ffmpeg','-v','error','-i','pipe:0','-t','0.48','-vn','-f','s16le','pipe:1'],input=clip)
    assert len(quiet)>24000 and not any(quiet), i
print('34 slides, 576 routes, one autoplay video per slide, replay from recap only.')
print(hashlib.sha256(path.read_bytes()).hexdigest(),path)
