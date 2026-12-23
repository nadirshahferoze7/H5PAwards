"""Package native H5P videos in the four-act branching scenario. No custom runtime."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED,ZipInfo
import os,json,uuid,re
from copy import deepcopy
root=Path(__file__).resolve().parents[1]
D=root/'dist';DL=D/'downloads';V=D/'motion'
source=DL/'Patient_Journey_4_Acts_v4.1.h5p'
stem='Patient_Journey_4_Acts_v5'
def place(e,x,y,w,h,size=None):
 e.update(x=x,y=y,width=w,height=h)
 if size:
  p=e['action']['params']
  p['text']=re.sub('font-size:[0-9]+%',f'font-size:{size}%',p['text'])
def convert(record):
 story=record['branchingScenario']
 nodes=[n for n in story['content'] if n['type']['library'].startswith('H5P.CoursePresentation ')]
 assert len(nodes)==34
 story['startScreen']['startScreenSubtitle']='<p>Select <strong>Start with narration</strong> to hear the project briefing. Use the video controls to pause or replay.</p>'
 assets={}
 story['endScreens'][0]['endScreenImage'].update(path='images/scene-33.jpg',mime='image/jpeg',width=600,height=600)
 for i,node in enumerate(nodes):
  v=node['type']['params']
  slide=v['presentation']['slides'][0]
  old=slide['elements']
  video=deepcopy(next(e for e in old if e['action']['library'].startswith('H5P.Audio ')))
  el=[e for e in old if e['action']['library'].split()[0] not in ('H5P.Audio','H5P.Image')]
  vid='videos/scene-%02d.mp4'%i
  poster='images/scene-%02d.jpg'%i
  sz=900 if i==2 else 600
  assets[vid]=D/'nursing-station.mp4' if i==2 else V/f'{i}.mp4'
  assets[poster]=D/'nursing-poster.jpg' if i==2 else V/f'{i}.jpg'
  video['action']=dict(library='H5P.Video 1.6',subContentId=str(uuid.uuid5(uuid.NAMESPACE_URL,'willow/scene/'+str(i))),
     metadata=dict(contentType='Video',title=f'{i:02} · '+node['type']['metadata']['title'],license='U'),
     params=dict(sources=[dict(path=vid,mime='video/mp4')],visuals=dict(controls=True,fit=True,
        poster=dict(path=poster,mime='image/jpeg',width=sz,height=sz,copyright={'license':'U'})),
        playback=dict(autoplay=True,loop=False)))
  if i==0:
   place(video,56,6,44,88)
   place(el[0],2.5,4,52,10,78)
   place(el[1],2.5,15,52,18,112)
   place(el[2],2.5,35,52,63,85)
   opening=json.loads((root/'storyboard.json').read_text())['opening']
   for item,text in zip(el,['PROJECT MANAGEMENT   /   FOUR ACTS',opening['challenge'],opening['purpose']+'<br/><br/>'+'<br/>'.join('<strong>'+role+'</strong> '+line for role,line in opening['steps'])+'<br/><br/>'+opening['note']]):
    par=item['action']['params']
    par['text']=re.sub(r'(?<=;">).*?(?=</span>)',lambda _:text,par['text'])
  elif i==33:
   place(video,58,8,42,84)
  elif i in (1,4,5,7,10,14,23,27,29,32):
   cut={1:62,4:62,5:44}.get(i,54)
   w=cut*.5
   place(video,100-w,0,w,cut)
   width=96-w
   place(el[0],2,1,width,10,78)
   place(el[1],2,11,width,13,114)
   place(el[2],2,24,width,cut-24,82 if i in (5,7,10,23,32) else 88)
   if i in (1,4):
    place(el[2],2,24,width,21,88)
    place(el[3],2,45,width,17,84)
  else:
   place(video,56,6,44,88)
   place(el[0],2.5,6,52,12,76)
   place(el[1],2.5,20,52,19,125 if i!=11 else 106)
   place(el[2],2.5,39,52,60,94 if i!=11 else 83)
  slide['elements']=[*el,video]
 return assets
def filename(suffix=''):
 return DL/(stem+suffix+'.h5p')
def put(out,name,data):
 info=ZipInfo(name,(2026,12,23,0,0,0));info.compress_type=ZIP_DEFLATED;info.external_attr=0o100644<<16
 out.writestr(info,data)
def build():
 with ZipFile(source) as src:
  manifest=json.loads(src.read('h5p.json'))
  deps=manifest['preloadedDependencies']
  deps[:]=[d for d in deps if d['machineName']!='H5P.Audio']
  deps.insert(0,dict(machineName='H5P.Video',majorVersion='1',minorVersion='6'))
  record=json.loads(src.read('content/content.json'))
  media=convert(record)
  story=record['branchingScenario']
  payload={'h5p.json':json.dumps(manifest,ensure_ascii=False).encode(),'content/content.json':json.dumps(record,ensure_ascii=False).encode()}
  for art in (story['startScreen']['startScreenImage'],story['endScreens'][0]['endScreenImage']):
   file='content/'+art['path']
   if art['path'] not in media:payload[file]=src.read(file)
  for dest,path in media.items():
   payload['content/'+dest]=path.read_bytes()
  for suffix in ('','_Content_Only'):
   file=filename(suffix)
   with ZipFile(file,'w') as out:
    if not suffix:
     for name in src.namelist():
      if name!='h5p.json' and not name.startswith('content/'):put(out,name,src.read(name))
    for name,data in payload.items():put(out,name,data)
   print(file.name,file.stat().st_size)
if __name__=='__main__':build()
