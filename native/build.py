"""Create a native Course Presentation. No client-side code added to H5P."""
import json,hashlib,zlib,struct,uuid,html,zipfile,os
from pathlib import Path
from copy import deepcopy
D=Path('dist'); OUT=D/'downloads';OUT.mkdir(exist_ok=True)
src=json.load(open('v5/native/content/content.json'))['branchingScenario']
p=[n['type']['params'] for n in src['content'] if n['type']['library'].startswith('H5P.CoursePresentation ')]
model=deepcopy(p[0])
model['override'].update(activeSurface=True,hideSummarySlide=True,enablePrintButton=False)
slides=model['presentation']['slides']=[]
d=json.JSONDecoder().raw_decode((D/'act.js').read_text().split('=',1)[1])[0]
manifest=json.load(open('v5/native/h5p.json'))
manifest.update(title='The Patient Journey',mainLibrary='H5P.CoursePresentation')
manifest['preloadedDependencies']=[a for a in manifest['preloadedDependencies'] if 'Branching' not in a['machineName']]
files={}
# Plain slide UI, including button fills. Text, routes, forms and media remain editable.
def canvas(rects):
 w,h=1600,800
 def chunk(tag,b):return struct.pack('>I',len(b))+tag+b+struct.pack('>I',zlib.crc32(tag+b))
 def color(c):return bytes.fromhex(c)
 rows=[bytearray(b'\0'+color('061f2d')*w)for _ in range(h)]
 for x,y,a,b,r,c in rects:
  x,y,a,b=round(x*16),round(y*8),round(a*16),round(b*8)
  for j in range(b):
   t=max(0,r-min(j,b-1-j));k=round(r-(r*r-t*t)**.5)
   rows[y+j][1+(x+k)*3:1+(x+a-k)*3]=color(c)*(a-2*k)
 return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(b''.join(rows),6))+chunk(b'IEND',b'')
def add(e,x,y,w,h):
 e.update(x=x,y=y,width=w,height=h);els.append(e);return e
def label(t,x,y,w,h,size=90,c='ffffff',strong=False,center=False):
 e=deepcopy(p[0]['presentation']['slides'][0]['elements'][0])
 a=e['action'];a['subContentId']=str(uuid.uuid5(uuid.NAMESPACE_URL,f'willow-native/{i}/{len(els)}'))
 a['metadata']['title']=t[:65]
 b=html.escape(t).replace('\n','<br/>')
 if strong:b='<strong>'+b+'</strong>'
 a['params']['text']=('<p style="text-align:center;">' if center else '<p>')+f'<span style="color:#{c};font-size:{size}%;">{b}</span></p>'
 add(e,x,y,w,h)
def button(title,n,y,x=3,w=55,h=10,secondary=False):
 rects.append((x,y,w,h,round(h*3.8),'194658' if secondary else '8beed9'))
 label(title,x+.3,y+(h-4.5)/2,w-.6,(h+4.5)/2,80 if len(title)>48 else 94,'ffffff' if secondary else '062431',True,True)
 add(dict(title=title,goToSlideType='specified',goToSlide=34 if n==-1 else n+1,invisible=False,backgroundOpacity=0,displayAsButton=False,alwaysDisplayComments=False),x,y,w,h)
for i,original in enumerate(p):
 els=[];rects=[]
 old=deepcopy(original['presentation']['slides'][0]['elements'])
 vid=old[-1];vp=vid['action']['params']
 files[vp['sources'][0]['path']]=(D/'nursing-station.mp4' if i==2 else D/'motion'/f'{i}.mp4').read_bytes()
 files[vp['visuals']['poster']['path']]=(D/'nursing-poster.jpg' if i==2 else D/'motion'/f'{i}.jpg').read_bytes()
 vp['playback']['autoplay']=False
 act=sum(i>=k for k in d['starts'])
 mint='91efda'
 if i<33: _,title,line,choices=d['s'][i]
 add(vid,60,3,39,69.333)
 label('Press ▶ on the video for narration',59,75,41,8,76,mint,True,True)
 if i==0:
  o=d['opening']
  label('WILLOW HOSPITAL    /    PROJECT MANAGEMENT    /    FOUR ACTS',3,3,56,8,72,mint,True)
  label(o['title'],3,11,56,14,155,'ffffff',True)
  label(o['challenge'],3,25,56,14,97,mint,True)
  label(o['purpose'],3,39,56,16,82)
  label('\n'.join(a+' '+b for a,b in o['steps']),3,55,56,28,75)
  label(o['note'],60,84,39,10,80,mint,True,True)
  button('Begin the visit',1,84,h=12)
 elif i==33:
  label('ALL FOUR ACTS COMPLETE    /    WILLOW HOSPITAL',3,2,56,8,76,mint,True)
  label('Journey complete',3,10,56,12,136,'ffffff',True)
  label(d['completion'],3,22,56,15,86)
  for j,(name,lesson) in enumerate(d['recap']):
   label(name,3,37+j*8,16,8,74,mint,True)
   label(lesson,19,37+j*8,40,8,74)
  button('Replay the journey',0,86,h=11)
 else:
  who='Team meeting' if i==11 else d['speakers'][i]
  label(f"ACT {act}   /   {d['heads'][act-1].upper()}   /   {who.upper()}",3,2,56,8,73,mint,True)
  label(title,3,10,56,13,112 if len(title)>30 else 126,'ffffff',True)
  facts=d['facts'].get(str(i))
  if i in (1,4):
   label(line,3,24,56,16,90)
   label('Use any fictional details. Example · 24 Willow Street · 555-0142',3,40,56,11,80,mint)
   add(old[4],3,52,26.5,27);add(old[5],31,52,27,27)
   button('Continue to nursing' if i==1 else 'Continue to the waiting area',choices[0][1],84,h=12)
  elif i==5:
   label(line,3,22,56,17,84)
   add(old[3],3,39,55,60)
   button('Continue after checking',6,84,60,39,12)
  else:
   by={1:84,2:74,3:65}[len(choices)]
   if facts:
    top={7:50,10:49,14:36,23:49,27:48,29:44,32:50}[i]
    label(line,3,22,56,top-22,76 if i in (14,32) else 82)
    cols=len(facts[0].split('|'))
    cut={2:[0,15,56],3:[0,26,41,56],4:[0,22,34,45,56]}[cols]
    if i==7:cut=[0,42,56]
    if i==23:cut=[0,21,56]
    ht=(by-top-1)/len(facts)
    for j,row in enumerate(facts):
     rects.append((3,top+j*ht,55,ht-.22,1,'103646' if j%2==0 else '0b2d3d'))
     for k,cell in enumerate(row.split('|')):
      label(cell,3+cut[k],top+j*ht,cut[k+1]-cut[k],ht,70 if cols==2 else 76,mint if k==0 or (j==0 and cols>2) else 'ffffff',k==0 or (j==0 and cols>2))
   else:label(line,3,24,56,by-25,89 if i==11 else 101)
   for j,(txt,n) in enumerate(choices):button(txt,n,by+j*11,h=10 if len(choices)>1 else 12)
  if i!=5 and i!=d['starts'][act-1]:button('Restart Act '+str(act),d['starts'][act-1],84,62,34,12,True)
 path=f'images/layout-{i:02}.png'
 files[path]=canvas(rects)
 slides.append(dict(elements=els,keywords=[],slideBackgroundSelector=dict(imageSlideBackground=dict(path=path,mime='image/png',width=1600,height=800,copyright={'license':'U'}))))
def dump(data):return json.dumps(data,ensure_ascii=False,separators=(',',':')).encode()
payload={'h5p.json':dump(manifest),'content/content.json':dump(model),**{'content/'+k:v for k,v in files.items()}}
def pack(name,entries):
 path=OUT/('Patient_Journey_HVP'+name+'.h5p')
 with zipfile.ZipFile(path,'w') as z:
  for k,v in entries.items():z.writestr(zipfile.ZipInfo(k,(2026,12,24,0,0,0)),v,zipfile.ZIP_DEFLATED if k.endswith(('.css','.js','.json','.svg')) else zipfile.ZIP_STORED)
 print(path,path.stat().st_size,hashlib.sha256(path.read_bytes()).hexdigest())
pack('_Content_Only',payload)
base=OUT/'Patient_Journey_4_Acts_v5.h5p'
if base.exists():
 with zipfile.ZipFile(base) as z:
  libs={k:z.read(k) for k in z.namelist() if '/' in k and not k.startswith(('content/','H5P.Branching','H5PEditor.Branching'))}
 pack('',{**payload,**libs})
 with zipfile.ZipFile(OUT/'Patient_Journey_HVP.h5p') as z:z.extractall('test')
