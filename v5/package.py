"""Build a short, self-contained H5P Branching Scenario from the frozen 4.1 export."""
from pathlib import Path
import json, zipfile, copy
ROOT=Path(__file__).resolve().parents[1]
DIST=ROOT/'dist'
DL=DIST/'downloads'
TITLE='The Patient Journey · At the nursing station'
OUT=DL/'Nursing_Station_v5.h5p'
with zipfile.ZipFile(DL/'Patient_Journey_4_Acts_v4.1.h5p') as src:
    manifest=json.loads(src.read('h5p.json'))
    manifest['title']=TITLE
    manifest['preloadedDependencies'].insert(0,dict(machineName='H5P.Video',majorVersion='1',minorVersion='6'))
    record=json.loads(src.read('content/content.json'))
    story=record['branchingScenario']
    old=story['content']
    nodes=story['content']=copy.deepcopy(old[2:8])
    story['title']=TITLE
    art=nodes[0]['type']['params']['presentation']['slides'][0]['elements'][2]['action']['params']['file']
    story['startScreen']=dict(startScreenTitle='At the nursing station',
        startScreenImage=art,startScreenAltText='A nurse at Willow Hospital',
        startScreenSubtitle='<p>You’re Alex. You just gave your address and phone number at reception. Listen to the nurse, choose your response and spot the extra work.</p><p>Use fictional details only. If the video is paused, press Play.</p>')
    story['l10n'].update(startScreenButtonText='Meet the nurse',endScreenButtonText='Replay the scene')
    story['endScreens']=[dict(endScreenTitle='One visit, two forms',contentId=-1,endScreenScore=0,
        endScreenSubtitle='<p>Asking Alex to type the same details twice adds work and creates another chance for an error. Keep the identity check and remove the duplicate entry.</p>',
        endScreenImage=art,endScreenAltText='The nursing station')]
    for idx,n in enumerate(nodes):
        if idx==1:
            for alt in n['type']['params']['branchingQuestion']['alternatives']:
                alt['nextContentId']-=2
        else:
            n['nextContentId']=idx+1 if idx<5 else -1
    nodes[-1]['proceedButtonText']='Finish'
    slide=nodes[0]['type']['params']['presentation']['slides'][0]
    audio,role,portrait,heading,dialogue=slide['elements']
    role.update(x=3,y=9,width=50,height=11)
    heading.update(x=3,y=24,width=50,height=23)
    dialogue.update(x=3,y=48,width=48,height=43)
    portrait.update(x=55,y=0,width=45,height=100)
    portrait['action']=dict(library='H5P.Video 1.6',subContentId='f05a3dc8-9e04-4775-aae2-d4824fb652f1',
        metadata=dict(contentType='Video',title='Nurse at Willow Hospital',license='U'),
        params=dict(sources=[dict(path='videos/nursing-station.mp4',mime='video/mp4')],
                    visuals=dict(fit=True,controls=True,poster=dict(path='images/nursing-poster.jpg',mime='image/jpeg',width=900,height=900,copyright={'license':'U'})),
                    playback=dict(autoplay=True,loop=False)))
    slide['elements']=[role,heading,dialogue,portrait]
    def paths(node):
        if isinstance(node,list):
            for x in node:yield from paths(x)
        if isinstance(node,dict):
            if 'path' in node:yield node['path']
            for x in node.values():yield from paths(x)
    files=set(paths(story))
    assert {p for p in files if p.startswith('audios/')}=={f'audios/visit-v3-{n}.mp3' for n in range(3,7)}
    assert 'H5P.Video 1.6' in src.read('H5P.CoursePresentation-1.25/semantics.json').decode()
    with zipfile.ZipFile(OUT,'w',compression=zipfile.ZIP_DEFLATED) as dest:
        for name in src.namelist():
            if not name.startswith('content/') and name!='h5p.json':
                dest.writestr(name,src.read(name))
        for name,obj in [('h5p.json',manifest),('content/content.json',record)]:
            dest.writestr(name,json.dumps(obj,ensure_ascii=False).encode())
        for path in sorted(files):
            data=(DIST/Path(path).name).read_bytes() if 'nursing-' in path else src.read('content/'+path)
            dest.writestr('content/'+path,data)
with zipfile.ZipFile(OUT) as result:
    assert not result.testzip()
    check=json.loads(result.read('content/content.json'))['branchingScenario']
    assert all('content/'+p in result.namelist() for p in paths(check))
    assert result.read('content/videos/nursing-station.mp4')==(DIST/'nursing-station.mp4').read_bytes()
    assert all('H5P.Video'!=k['machineName'] or 'H5P.Video-1.6/library.json' in result.namelist() for k in manifest['preloadedDependencies'])
    assert 'H5P.Audio' not in json.dumps(check['content'][0])
    def routes(n):
        if n==-1:return [[]]
        item=check['content'][n]
        links=([a['nextContentId'] for a in item['type']['params']['branchingQuestion']['alternatives']]
               if 'BranchingQuestion' in item['type']['library'] else [item['nextContentId']])
        assert all(x==-1 or n<x<len(check['content']) for x in links)
        return [[n]+p for x in links for p in routes(x)]
    assert routes(0)==[[0,1,3,4,5],[0,1,2,3,4,5]]
    print(OUT,OUT.stat().st_size,'bytes. All media present. Both responses reach Finish.')
