"""Keep Course Presentation's two initial slide mounts free of a second voice."""
from pathlib import Path
from zipfile import ZipFile
from copy import deepcopy
import json, uuid, hashlib
directory = Path('dist/downloads')
out = directory/'Patient_Journey_Audio.h5p'
with ZipFile(directory/'Patient_Journey_Aligned.h5p') as src, ZipFile(out, 'w') as dest:
    data = json.loads(src.read('content/content.json'))
    slides = data['presentation']['slides']
    assert len(slides) == 34
    for slide in slides:
        for element in slide['elements']:
            if 'goToSlide' in element:
                assert element['goToSlideType']=='specified'
                if element['goToSlide'] > 1:
                    element['goToSlide'] += 1
    # The player attaches slots 1 and 2 at startup. No slide links to slot 2.
    # Keep a still version of the opener here for a safe manual preview.
    guard = deepcopy(slides[0])
    for el in guard['elements']:
        action = el.get('action')
        if not action: continue
        action['subContentId'] = str(uuid.uuid5(uuid.NAMESPACE_URL, 'willow-still/'+action['subContentId']))
        if action['library'].startswith('H5P.Video '):
            image = action['params']['visuals']['poster']
            action.update(library='H5P.Image 1.1',params={'file':image,'alt':'Willow Hospital reception'},
                          metadata={'contentType':'Image','license':'U','title':'Silent opening preview for preloading'})
        elif 'If the sound is off' in action['params']['text']:
            action['metadata']['title']='The Patient Journey'
            action['params']['text']=action['params']['text'].replace('If the sound is off, press play on the video.', 'Use fictional details only.')
        assert action['library'] in ('H5P.Image 1.1','H5P.AdvancedText 1.1')
    slides.insert(1,guard)
    for item in src.infolist():
        buf=src.read(item)
        if item.filename=='content/content.json':
            buf=json.dumps(data,ensure_ascii=False,separators=(',',':')).encode()
        dest.writestr(item,buf)
print(out,hashlib.sha256(out.read_bytes()).hexdigest())
