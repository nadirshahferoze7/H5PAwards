from playwright.sync_api import sync_playwright
import json,re
from pathlib import Path
from collections import Counter
from zipfile import ZipFile
root=Path('test')
def read(p):return json.loads((root/p).read_text())
manifest=read('h5p.json')
slides=read('content/content.json')['presentation']['slides']
story=json.JSONDecoder().raw_decode(Path('dist/act.js').read_text().split('=',1)[1])[0]
def walk(i):
 if i==33:return 1
 choices=[k for _,k in story['s'][i][3]]
 targets=[e['goToSlide']-1 for e in slides[i]['elements'] if 'goToSlide'in e and not e['title'].startswith('Restart')]
 assert targets==[33 if k==-1 else k for k in choices],(i,targets,choices)
 return sum(walk(k) for k in targets)
assert walk(0)==576
print('576 routes verified')
scripts=[];visited=set()
def dep(a):
 k='{machineName}-{majorVersion}.{minorVersion}'.format(**a)
 if k in visited:return
 visited.add(k)
 l=read(k+'/library.json')
 for b in l.get('preloadedDependencies',[]):dep(b)
 for x in l.get('preloadedJs',[]):scripts.append('<script src="test/'+k+'/'+x['path']+'"></script>')
 for x in l.get('preloadedCss',[]):scripts.append('<link rel="stylesheet" href="test/'+k+'/'+x['path']+'">')
for a in manifest['preloadedDependencies']:dep(a)
s=Path('native/host.html').read_text().replace('<script>\nH5P.preventInit', '\n'.join(scripts)+'<script>\nH5P.preventInit').replace('<div id="target">','<div id="target" class="h5p-content">')
Path('check.html').write_text(s)
pw=sync_playwright().start()
browser=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
page=browser.new_page(viewport={'width':1300,'height':850})
page.set_default_timeout(4000)
errors=[]
page.on('pageerror',lambda e:(errors.append(e),print(e.stack[:350])))
page.on('console',lambda m:print(m.text[:160]) if m.type=='error' and '404' not in m.text else None)
page.add_init_script("""window.overlaps=[];window.record=()=>{const v=[...document.querySelectorAll('audio,video')].filter(a=>!a.paused&&!a.ended&&!a.muted&&a.readyState>2);if(v.length>1)overlaps.push(v.map(x=>x.currentSrc.slice(-13)))};document.addEventListener('playing',record,true);setInterval(record,12)""")
page.goto('http://127.0.0.1:8765/check.html')
page.wait_for_timeout(900)
print(page.locator('body').inner_text()[:300],page.evaluate("document.querySelector('.h5p-current')?.outerHTML.slice(0,500)"))
def check(i):
 page.wait_for_timeout(350)
 assert page.evaluate("Array.from(document.querySelectorAll('video,audio')).every(a=>a.paused)"),i
 v=page.locator('.h5p-current video')
 v.click()
 page.wait_for_timeout(160)
 if v.evaluate('v=>v.paused'):v.evaluate('v=>v.play()')
 page.wait_for_function("document.querySelector('.h5p-current video').currentTime>0.45")
 if i in (5,11,14,33):
  import base64
  shot=base64.b64encode(page.locator('#target').screenshot(type='jpeg',quality=68)).decode()
  for offset in range(0,len(shot),5000):print('shot',i,shot[offset:offset+5000])
 assert page.evaluate('player.currentSlideIndex')==i,i
 b=page.evaluate("""()=>{let s=document.querySelector('.h5p-current');let v=s.querySelector('video');let a=s.querySelector('a.h5p-press-to-go');let r=a.getBoundingClientRect();return [s.id,v?.paused,v?.currentTime,document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)?.className,[...s.querySelectorAll('.h5p-element,.h5p-element-inner,.h5p-element-outer')].filter(x=>x.scrollHeight>x.clientHeight+2||x.scrollWidth>x.clientWidth+2).map(x=>[x.innerText.slice(0,20),x.scrollHeight-x.clientHeight,x.scrollWidth-x.clientWidth]),s.style.backgroundImage.slice(-16)]}""")
 print(i,b)
 assert not b[1] and 'press-to-go' in b[3]
 if i in (1,4):
  fields=page.locator('.h5p-current textarea')
  fields.nth(0).fill('Example Street')
  fields.nth(1).fill('555123')
 if i==5:
  print('quiz',page.locator('.h5p-current').inner_text()[:400])
  page.locator('.h5p-current .h5p-answer').first.click()
  page.locator('.h5p-current .h5p-answer').nth(1).click()
  page.locator('.h5p-current .h5p-question-check-answer').first.click()
  page.wait_for_timeout(300)
  assert page.evaluate('player.getScore()')==2
  print('quiz score',page.evaluate('player.getScore()'))
 return b
for i in range(34):
 check(i)
 page.locator('.h5p-current a.h5p-press-to-go').nth(int(i in (2,27,29))).click()
page.wait_for_timeout(500)
print('Overlap samples',page.evaluate('overlaps.length'),page.evaluate('overlaps.slice(0,3)'))
print('Replay',page.evaluate('player.currentSlideIndex'))
assert not errors
assert not page.evaluate('overlaps.length')
assert page.evaluate('player.currentSlideIndex')==0
