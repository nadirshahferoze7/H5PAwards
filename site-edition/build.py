"""Build the H5P edition from the approved website. Python 3.9+, no network."""
import json, zipfile, hashlib
from pathlib import Path
root=Path(__file__).resolve().parents[1]
dist=root/'dist'
def read(name): return (dist/name).read_text(encoding='utf-8')
def js(data): return json.dumps(data,ensure_ascii=False,separators=(',',':'))
web=read('act.js')
d=json.JSONDecoder().raw_decode(web.split('=',1)[1])[0]
html=read('index.html')
assets={}
params={}
fields=[]
def field(name,label,t='text',**kw):return dict(name=name,label=label,type=t,**kw)
def group(key,label,values):
    groupFields=[]
    params[key]={}
    for desc,value in values:
        params[key][desc['name']]=value
        groupFields.append(desc)
    fields.append(field(key,label,'group',fields=groupFields,importance='high',expanded=False))
def text(k,label,v):return (field(k,label),v)
def media(i):
    mp4='nursing-station.mp4' if i==2 else f'motion/{i}.mp4'
    poster='nursing-poster.jpg' if i==2 else f'motion/{i}.jpg'
    audio='briefing.mp3' if i==0 else 'closing.mp3' if i==33 else f'visit-v3-{i}.mp3'
    values=[]
    for kind,folder,src,mime in [('video','videos',mp4,'video/mp4'),('audio','audios',audio,'audio/mpeg'),('image','images',poster,'image/jpeg')]:
        path=f'{folder}/scene-{i:02}'+Path(src).suffix
        assets[path]=(dist/src).read_bytes()
        obj=dict(path=path,mime=mime,copyright={'license':'U'})
        values.append((field(kind,dict(video='Animation with narration',audio='Reduced motion narration',image='Poster')[kind],kind),obj if kind=='image' else [obj]))
    return values
intro=d['opening']
v=[text(k,k.title(),intro[k]) for k in ['title','challenge','purpose','note']]
for j,(a,b) in enumerate(intro['steps']):
    v.extend([text('role'+str(j),'Role '+str(j+1),a),text('step'+str(j),'Task '+str(j+1),b)])
v.append(text('begin','Begin button','Begin the visit'))
group('scene0','00 · Opening',v+media(0))
for i,(_,title,line,choices) in enumerate(d['s'][1:],1):
    v=[text('title','Heading',title),text('speaker','Speaker','Team meeting' if i==11 else d['speakers'][i])]
    for j,x in enumerate(line.split('\n')):v.append(text('line'+str(j),'Dialogue '+str(j+1),x))
    for j,row in enumerate(d['facts'].get(str(i),[])):v.append(text('row'+str(j),'Row '+str(j+1)+' (separate columns with |)',row))
    if i==5:
        for j,x in enumerate(['Typing the same address twice','Waiting for details to be re-entered','Checking the patient’s identity']):
            v.extend([text('option'+str(j),'Answer '+str(j+1),x),(field('correct'+str(j),'Correct','boolean'),j!=2)])
    for j,(label,n) in enumerate(choices):
        if i in (1,4,5):label='Check answers' if i==5 else 'Submit details'
        v.extend([text('button'+str(j),'Button '+str(j+1),label),(field('next'+str(j),'Destination '+str(j+1),'select',options=[dict(value=str(k),label=str(k)+' · '+d['s'][k][1]) for k in range(i+1,33)]+[dict(value='-1',label='33 · Recap')]),str(n))])
    group('scene'+str(i),f'{i:02} · '+title,v+media(i))
v=[text('title','Heading','Journey complete'),text('completion','Summary',d['completion'])]
for j,(a,b) in enumerate(d['recap']):v.extend([text('concept'+str(j),'Concept',a),text('lesson'+str(j),'Lesson',b)])
for j,x in enumerate(d['closing']['transcript']):v.append(text('paragraph'+str(j),'Transcript paragraph',x))
group('scene33','33 · Project recap',v+media(33))
group('acts','Progress labels',[text('act'+str(i),'Act '+str(i+1),x) for i,x in enumerate(d['heads'])])
# Preserve the site template, CSS, event handlers and breakpoints.
markup=html[html.index('<style>'):html.index('<script')].replace(' poster="nursing-poster.jpg?v=layers1"','')
player=web[web.index('const main=document'):web.index('function openAct()')]
def replace(a,b):
    global player
    assert a in player,a
    player=player.replace(a,b)
player=player[:player.index('function selectClip')]+"""
function selectClip(i){
 const item=items[i]
 original=url(item.audio[0])
 film.poster=url(item.image)
 film.preload='none'
 if(window.matchMedia('(prefers-reduced-motion: reduce)').matches)track.src=original
 else {audio=film;film.src=url(item.video[0])}
}
"""+player[player.index('film.onerror='):]
replace(' audio.pause()',' for(const p of [film,track])p.pause()')
replace('const speak=()=>audio.play().catch(sound)',"""const speak=()=>{
 const active=audio
 for(const other of [track,film])if(other!==active)other.pause()
 active.play().catch(sound)
}""")
replace('if(media===audio)sound()','if(media!==audio)media.pause();else sound()')
replace("history.replaceState(null,'',location.pathname+location.search);",'')
replace("document.querySelector('#photo').style.backgroundImage='url('+pic+'.jpg)'","document.querySelector('#photo').style.backgroundImage='none'")
replace("'+closing.art+'","") # discard the unused image placeholder
replace('<img class="team" src="" alt="'+"""'"""+'+closing.alt+'+"""'"""+'">','<img class="team" alt="">')
replace("if(i===-1){","if(i===-1){\n  done()")
replace("function showBrief(auto=false){","function showBrief(auto=false){\n resetAttempt()")
replace("Journey complete</h1>","'+esc(items[33].title)+'</h1>")
replace("Begin the visit</button>","'+esc(items[0].begin)+'</button>")
replace("i===11?'Team meeting':speakers[i]","speakers[i]")
replace("['Typing the same address twice','Waiting for details to be re-entered','Checking the patient’s identity']","answers")
replace("x.checked===(k!==2)","x.checked===correct[k]")
replace("quiz?'Check answers':'Submit details'","esc(items[i].button0)")
replace("'Hint: Typing the same address twice, Waiting for details to be re-entered'","'Hint: '+answers.filter((_,k)=>correct[k]).map(plain).join(', ')")
replace("Select two answers.","'+instruction+'")
replace("main.querySelector('.visit').onclick=()=>go(1)","main.querySelector('.visit').onclick=()=>go(1)")
script=Path(__file__).with_name('player.js').read_text().replace('/*TEMPLATE*/',js('<!doctype html><html lang="en"><head><meta charset="utf-8"></head><body>'+markup+'</body></html>')).replace('/*COUNTS*/',js([[len(t.split('\n')),len(c),len(d['facts'].get(str(i),[]))] for i,(_,h,t,c) in enumerate(d['s'])])).replace('/*SITE*/',player)
name='H5P.WillowJourney'
dep=dict(machineName=name,majorVersion=1,minorVersion=0)
lib=dict(**dep,title='The Patient Journey',patchVersion=0,runnable=1,embedTypes=['iframe'],fullscreen=1,preloadedJs=[dict(path='journey.js')],coreApi=dict(majorVersion=1,minorVersion=24))
manifest=dict(title='The Patient Journey',language='en',mainLibrary=name,embedTypes=['iframe'],license='U',preloadedDependencies=[dep])
out=dist/'downloads'/'Patient_Journey_Site_Edition.h5p'
out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(out,'w') as z:
    def put(path,data):z.writestr(zipfile.ZipInfo(path,(2026,12,24,0,0,0)),data)
    put('h5p.json',js(manifest))
    put('content/content.json',js(params))
    for path,data in assets.items():put('content/'+path,data)
    for path,data in [('library.json',js(lib)),('semantics.json',js(fields)),('journey.js',script)]:put(name+'-1.0/'+path,data)
print(out,hashlib.sha256(out.read_bytes()).hexdigest())
