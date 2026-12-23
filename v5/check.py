"""Check the actual exports, routes and decoded A/V. Run after verify.py."""
from course import *
import numpy as np,subprocess as sp,sys
def visit(x):
 if isinstance(x,dict):
  if 'path' in x:yield x['path']
  for y in x.values():yield from visit(y)
 if isinstance(x,list):
  for y in x:yield from visit(y)
def paths(nodes,i=0):
 if i==-1:return [()]
 n=nodes[i]
 edges=([a['nextContentId'] for a in n['type']['params']['branchingQuestion']['alternatives']]
  if 'BranchingQuestion' in n['type']['library'] else [n['nextContentId']])
 assert all(k>i or (k==-1 and i==len(nodes)-1) for k in edges)
 return [(i,)+p for k in edges for p in paths(nodes,k)]
with ZipFile(source) as src:
 original=json.loads(src.read('content/content.json'))
 before=original['branchingScenario']['content']
 old=paths(before)
 expected=deepcopy(original)
 assets=convert(expected)
 assert len(old)==576
def compare(z):
 assert not z.testzip() and len(z.namelist())==len(set(z.namelist()))
 assert not any(s.startswith('/') or '..' in s.split('/') for s in z.namelist())
 assert not (set('content/'+p for p in visit(expected))-set(z.namelist()))
 rec=json.loads(z.read('content/content.json'));assert rec==expected
 manifest=json.loads(z.read('h5p.json'));assert manifest['mainLibrary']=='H5P.BranchingScenario'
 assert sum(a['machineName']=='H5P.Video' for a in manifest['preloadedDependencies'])==1
 nodes=rec['branchingScenario']['content']
 assert paths(nodes)==old and nodes[-1]['proceedButtonText']=='Finish'
 assert len(nodes)==42
 count=0
 for j,n in enumerate(nodes):
  if 'BranchingQuestion' in n['type']['library']:
   assert n==before[j];continue
  def el(node):return node['type']['params']['presentation']['slides'][0]['elements']
  actions=[e['action'] for e in el(n)]
  def nonmedia(node):
   for e in el(node):
    action=e['action'];lib=action['library'].split()[0]
    if lib not in ('H5P.Audio','H5P.Image','H5P.Video'):
     yield lib,re.sub(r'font-size:\d+%','',json.dumps(action['params'],sort_keys=True))
  if j==0:
   assert 'faster without increasing errors' in str(n) and 'fictional details' in str(n)
  else:assert list(nonmedia(n))==list(nonmedia(before[j]))
  assert not any('H5P.Audio' in a['library'] for a in actions)
  video,=[a['params'] for a in actions if a['library']=='H5P.Video 1.6']
  assert video['playback']==dict(autoplay=True,loop=False) and video['visuals']['controls']
  assert video['sources'][0]['path']==f'videos/scene-{count:02}.mp4'
  assert all(e['x']+e['width']<=100.01 and e['y']+e['height']<=100.01 for e in el(n))
  count+=1
 assert count==34
 for p,f in assets.items():assert z.read('content/'+p)==f.read_bytes()
 print(z.filename,'34 scenes, 8 decisions, 576 identical paths to Finish. All files match.',flush=True)
with ZipFile(filename()) as full,ZipFile(filename('_Content_Only')) as small:
 compare(full);compare(small)
 for name in small.namelist():assert small.read(name)==full.read(name)
 for d in json.loads(full.read('h5p.json'))['preloadedDependencies']:
  path='{machineName}-{majorVersion}.{minorVersion}/'.format(**d)
  lib=json.loads(full.read(path+'library.json'))
  for key in ['preloadedJs','preloadedCss']:
   for a in lib.get(key,[]):assert full.getinfo(path+a['path']).file_size>0
if '--fast' in sys.argv:sys.exit()
def decode(f,*args):
 return sp.check_output(['ffmpeg','-v','error','-xerror','-threads','1','-filter_threads','1','-i',str(f),*args,'-'])
def wave(f):
 return np.frombuffer(decode(f,'-vn','-ar','12000','-ac','1','-f','f32le'),'<f4')
for i in range(34):
 clip=assets[f'videos/scene-{i:02}.mp4']
 a=wave(D/('briefing.mp3' if i==0 else 'closing.mp3' if i==33 else f'visit-v3-{i}.mp3'))
 b=wave(clip)[3600 if i==2 else 0:]
 assert len(b)>=len(a)
 corr=np.corrcoef(a,b[:len(a)])[0,1]
 frames=np.frombuffer(decode(clip,'-an','-vf','scale=150:150:flags=area,format=gray','-f','rawvideo'),np.uint8).reshape(-1,150,150)
 assert abs(len(frames)/(30 if i==2 else 24)-len(b)/12000-(.3 if i==2 else 0))<.08
 delta=np.abs(frames.astype('i2')-frames[0])
 drift=delta[:,3:24,3:23].mean()
 motion=delta.max()
 print(i,'audio match %.4f, fixed corner drift %.3f, peak motion %d'%(corr,drift,motion),flush=True)
 assert corr>.94 and drift<1.5 and motion>15
