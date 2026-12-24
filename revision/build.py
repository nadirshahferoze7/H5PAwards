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
 w,h=1600,900
 def chunk(tag,b):return struct.pack('>I',len(b))+tag+b+struct.pack('>I',zlib.crc32(tag+b))
 def color(c):return bytes.fromhex(c)
 rows=[bytearray(b'\0'+color('062332')*w)for _ in range(h)]
 for x,y,a,b,r,c in rects:
  x,y,a,b=round(x*16),round(y*9),round(a*16),round(b*9)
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
def rect(x,y,w,h,color,r=0):rects.append((x,y,w,h,r,color))
mint='95f0db'
white='ffffff'
def button(title,n,y,x=3.5,w=51.5,h=11,option=None,secondary=False):
 if option is not None:
  rect(x,y,w,h,'477580',14)
  rect(x+.13,y+.23,w-.26,h-.46,'103746',12)
  rect(x+1.1,y+h/2-3,3.37,6,'265566',26)
  label('ABC'[option],x+2.12,y+h/2-2.06,2.4,5.4,83,mint,True)
  left=x+5.6
  size=87 if len(title)<47 else 80
  label(title,left,y+h/2-(4.25 if len(title)>60 else 2.08),w-6,h, size,white,True)
 else:
  rect(x,y,w,h,'255062' if secondary else mint,18)
  label(title,x+1.65,y+h/2-2.13,w-6,7.55,92 if secondary else 99,white if secondary else '052b38',True)
  if not secondary:
   for k in range(-11,12):rect(x+w-2.33-abs(k)*.06,y+h/2+k/9,.31,.15,'063444')
 add(dict(title=title,goToSlideType='specified',goToSlide=34 if n==-1 else n+1,invisible=False,backgroundOpacity=0,displayAsButton=False,alwaysDisplayComments=False),x,y,w,h)
small=zipfile.ZipFile(OUT/'Patient_Journey_Moodle.h5p')
for i,original in enumerate(p):
 els=[];rects=[]
 old=deepcopy(original['presentation']['slides'][0]['elements'])
 vid=old[-1];vp=vid['action']['params']
 files[vp['sources'][0]['path']]=Path(f'revision/media/{i}.mp4').read_bytes()
 poster=vp['visuals']['poster'];poster.update(width=420,height=420)
 files[poster['path']]=small.read('content/'+poster['path'])
 vp['playback'].update(autoplay=True,loop=False)
 act=sum(i>=k for k in d['starts'])
 if i<33: _,title,line,choices=d['s'][i]
 rect(57.5,0,42.5,100,'0b2d3d')
 add(vid,59.75,4,38,67.556)
 for j in range(4):rect(59.75+j*9.65,75,9.04,.72,mint if j<act else '416271',3)
 rect(3.5,6,2.45,1.24,mint);rect(4.38,4.44,.7,4.36,mint)
 who='Team meeting' if i==11 else ('Project recap' if i==33 else d['speakers'][i])
 label('WILLOW HOSPITAL    /    '+('PROJECT MANAGEMENT' if i==0 else 'ACT '+str(act)+'    /    '+who.upper()),7,4.2,48,7,75,mint,True)
 label('ACT '+str(act)+' OF 4    /    '+d['heads'][act-1].upper() if 0<i<33 else ('FOUR ACTS    /    WILLOW HOSPITAL' if i==0 else 'ALL FOUR ACTS COMPLETE'),59.75,78.2,38,6,72,mint,True)
 if i==5:button('Continue after checking',6,85,59.75,38,11)
 elif i==0:label('If the sound is off, press play on the video.',59.75,86,38,12,84,'d1e6ed')
 elif i==33:label('Check-in now takes half the time.',59.75,86,38,11,90,white,True)
 elif i!=d['starts'][act-1]:button('Restart Act '+str(act),d['starts'][act-1],85,59.75,38,11,secondary=True)
 else:label('Use the video controls to pause or replay.',59.75,86,38,11,82,'d1e6ed')
 if i==0:
  o=d['opening']
  label(o['title'],3.5,14,52,13,174,white,True)
  label(o['challenge'],3.5,29,52,12,96,mint,True)
  label(o['purpose'],3.5,42,52,16,86)
  for j,(a,b) in enumerate(o['steps']):
   label('0'+str(j+1),3.5,[56,64,75][j],4,7,77,mint,True)
   label(a+' '+b,7.8,[56,64,75][j],47.2,10,76)
  button('Begin the visit',1,85)
 elif i==33:
  label('Journey complete',3.5,12,52,11,149,white,True)
  label(d['completion'],3.5,24,52,13,87)
  for j,(a,b) in enumerate(d['recap']):
   y=36+7.85*j
   rect(3.5,y,51.5,.12,'35606a')
   label(a,3.5,y+1.15,14,6.5,74,mint,True)
   # Short single-line descriptions leave space around the dividers.
   text=[
    'You spotted overprocessing in the second form.',
    'You set the scope, team, goals and timeline.',
    'You saw faster check-in but more errors.',
    'You followed a record from reception to nursing.',
    'You found neither desk checked for changes.',
    'You used Plan, Do, Check, Act to test a fix.'
   ][j]
   label(text,18,y+1.15,37,6.5,75)
  button('Replay the journey',0,85)
 else:
  facts=d['facts'].get(str(i))
  title_y=12
  label(title,3.5,title_y,52,15,112 if len(title)>30 else 132 if len(title)>24 else 143,white,True)
  if i in (1,4):
   label(line,3.5,26,52,15,96)
   rect(3.5,42,51.5,13,'104155',14)
   label('Use fictional details only. For example',5,42.7,49,6,82,mint,True)
   label('24 Willow Street    ·    555-0142',5,48.5,49,6,88)
   add(old[4],3.5,58,25,23);add(old[5],30,58,25,23)
   button('Continue to nursing' if i==1 else 'Continue to the waiting area',choices[0][1],85)
  elif i==5:
   label(line,3.5,23,52,16,83)
   add(old[3],3.5,39,51.5,57)
  else:
   y={1:85,2:72,3:63}[len(choices)]
   if facts:
    top={7:47,10:47,14:36,23:47,27:47,29:43,32:47}[i]
    label(line,3.5,22,52,top-22,80 if i in (14,32,23) else 85)
    cols=len(facts[0].split('|'))
    cut={2:[0,11,51.5],3:[0,25,39,51.5],4:[0,22,32,42,51.5]}[cols]
    if i==7:cut=[0,39,51.5]
    if i==23:cut=[0,18.6,51.5]
    if i==29:cut=[0,23,51.5]
    ht=(y-top-2)/len(facts)
    for j,row in enumerate(facts):
     rect(3.5,top+j*ht,51.5,ht-.2, '174555' if j==0 and cols>2 else '0e3243')
     for k,cell in enumerate(row.split('|')):
      label(cell,4.2+cut[k],top+j*ht+max(0,(ht-4.55)/2),cut[k+1]-cut[k]-.65,ht,70 if cols==2 and i!=29 else 76,mint if k==0 or (j==0 and cols>2) else white,k==0 or (j==0 and cols>2))
   elif i==11:
    for j,turn in enumerate(line.split('\n')):
     role,speech=turn.split(' · ',1)
     row=[22,31.8,41.6,51.4][j]
     label(role,3.5,row,9.4,7,78,mint,True)
     label(speech,13,row,42,9.7,79)
   else:
    label(line,3.5,26,51.5,y-34,100)
   if len(choices)>1 and not facts and i!=11:label('CHOOSE YOUR RESPONSE',3.5,y-8,51.5,7,74,mint,True)
   for j,(txt,n) in enumerate(choices):
    button(txt,n,y+j*(12.8 if len(choices)==2 else 11.4),h=10 if len(choices)==3 else 11,option=j if len(choices)>1 else None)
 path=f'images/layout-{i:02}.png'
 files[path]=canvas(rects)
 slides.append(dict(elements=els,keywords=[],slideBackgroundSelector=dict(imageSlideBackground=dict(path=path,mime='image/png',width=1600,height=900,copyright={'license':'U'}))))
def dump(data):return json.dumps(data,ensure_ascii=False,separators=(',',':')).encode()
payload={'h5p.json':dump(manifest),'content/content.json':dump(model),**{'content/'+k:v for k,v in files.items()}}
def pack(name,entries):
 path=OUT/('Patient_Journey'+name+'.h5p')
 with zipfile.ZipFile(path,'w') as z:
  for k,v in entries.items():z.writestr(zipfile.ZipInfo(k,(2026,12,24,0,0,0)),v,zipfile.ZIP_DEFLATED if k.endswith(('.css','.js','.json','.svg')) else zipfile.ZIP_STORED)
 print(path,path.stat().st_size,hashlib.sha256(path.read_bytes()).hexdigest())
pack('_Aligned',payload)
