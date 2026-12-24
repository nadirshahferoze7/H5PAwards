from playwright.sync_api import sync_playwright
import json
pw=sync_playwright().start()
browser=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
base='http://127.0.0.1:8765/'
errors=[]
def page(url,width=1440,height=810,reduced=False):
 p=browser.new_page(viewport=dict(width=width,height=height),reduced_motion='reduce' if reduced else 'no-preference')
 p.on('pageerror',lambda e: (errors.append(e),print('error',e.stack[:450])))
 p.goto(base+url)
 p.wait_for_timeout(450)
 return p
from pathlib import Path
site=json.JSONDecoder().raw_decode(Path('dist/act.js').read_text().split('=',1)[1])[0]
content=json.loads(Path('test/content/content.json').read_text())
def walk(i):
 if i==-1:return 1
 n=content['scene'+str(i)]
 destinations=[v for k,v in n.items() if k.startswith('next')]
 if i==0:destinations=['1']
 assert list(map(int,destinations))==[k for _,k in site['s'][i][3]]
 return sum(walk(int(j)) for j in destinations)
assert walk(0)==576
print('576 matching routes')
def check(p,w,i):
 f=p.frames[-1]
 assert f.locator('main').count()
 for page in (f,w):
  page.wait_for_function('''() => [...document.querySelectorAll('video,audio')].some(a=>!a.paused&&a.currentTime>0)''',timeout=5000)
  assert page.evaluate("document.querySelectorAll('video,audio').length")==2
  assert page.evaluate("Array.from(document.querySelectorAll('video,audio')).filter(a=>!a.paused).length")==1
  page.evaluate("document.querySelector('#voice').click()")
  assert page.evaluate("Array.from(document.querySelectorAll('video,audio')).every(a=>a.paused)")
  page.evaluate("document.querySelector('#voice').click()")
 def geom(x):
  return x.evaluate("""[...document.querySelectorAll('button, h1,h2, input, table, label,video,footer,main p')].map(e=>{let r=e.getBoundingClientRect();return [e.tagName,Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)]})""")
 assert geom(f)==geom(w),(i,geom(f),geom(w))
 assert f.locator('main').inner_text()==w.locator('main').inner_text(),(i,f.locator('main').inner_text(),w.locator('main').inner_text())
 assert f.evaluate("document.querySelector('video').src").endswith('scene-%02d.mp4'%i)
def advance(page,i):
 page.evaluate("""i=>{
 if(i===0)return document.querySelector('.visit').click()
 if(i===33)return document.querySelector('.replay').click()
 const form=document.querySelector('form')
 if(form){
 const inputs=form.querySelectorAll('input')
 if(i===5){
 form.requestSubmit()
 if(!document.querySelector('#msg').innerText.startsWith('Hint:')) throw Error('hint')
 inputs[0].click();inputs[1].click()
 }else{inputs[0].value='Test Street';inputs[1].value='987'}
 form.requestSubmit();return
 }
 const choices=[...document.querySelectorAll('main .choices button, main button.primary')]
 choices[[2,27,29].includes(i)?1:0].click()
 }""",i)
for width,height in [(1440,810),(390,670)]:
 p=page('check.html',width,height)
 w=page('dist/',width,height)
 f=p.frames[-1]
 for i in range(34):
  check(p,w,i)
  advance(f,i)
  advance(w,i)
 assert len(p.evaluate('results'))==1
 print(width,'34 matching layouts and active media checks',p.evaluate('results'))
 assert f.locator('.visit').count()
 f.evaluate("document.querySelector('.visit').click();document.querySelector('#restart').click()")
 assert f.locator('.visit').count()
 p.close();w.close()
p=page('check.html',reduced=True)
f=p.frames[-1]
f.evaluate("""()=>{window.overlap=false;document.addEventListener('play',()=>{if([...document.querySelectorAll('video,audio')].filter(a=>!a.paused).length>1)window.overlap=true},true)}""")
for i in range(33):advance(f,i)
p.wait_for_timeout(350)
assert not f.evaluate('window.overlap')
assert f.evaluate("document.querySelector('video').paused && !document.querySelector('audio').paused")
advance(f,33)
assert f.evaluate("document.querySelector('video').paused && document.querySelector('audio').paused")
assert not errors
print('Reduced motion and rapid advance passed')
browser.close()
