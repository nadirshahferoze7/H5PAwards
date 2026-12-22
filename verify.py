"""Run with Python 3 from the source folder after extracting the archive."""
from pathlib import Path
import json,zipfile,html,re,hashlib
root=Path(__file__).resolve().parent
dist=root/'dist'
d=json.loads((root/'storyboard.json').read_text())
lines=json.loads((root/'lines.json').read_text())
s=d['s']
assert json.JSONDecoder().raw_decode((dist/'act.js').read_text().split('=',1)[1])[0]==d
def routes(i,edges,last):
 if i==-1:return [()]
 assert i in edges
 out=[]
 for j in edges[i]:
  assert i<j or (i==last and j==-1)
  out.extend((i,)+rest for rest in routes(j,edges,last))
 return out
paths=routes(0,{i:[n for l,n in v[3]] for i,v in enumerate(s)},32)
assert len(paths)==576 and set().union(*map(set,paths))==set(range(33))
assert all(t[-1]==32 and all(a in t for a in d['starts']) for t in paths)
assert len({hashlib.sha256(p.read_bytes()).digest() for p in dist.glob('visit-v3-*.mp3')})==33
files=list((dist/'downloads').glob('*_v4.1*.h5p'))
assert len(files)==2
for path in files:
 with zipfile.ZipFile(path) as z:
  assert not z.testzip()
  assert json.loads(z.read('h5p.json'))['mainLibrary']=='H5P.BranchingScenario'
  b=json.loads(z.read('content/content.json'))['branchingScenario']
  assert b['endScreens'][0]['endScreenTitle']=='All four acts complete'
  assert b['endScreens'][0]['endScreenImage']['path']=='images/celebration.png'
  assert d['completion'] in b['endScreens'][0]['endScreenSubtitle']
  assert b['l10n']['startScreenButtonText']=='Start with narration'
  opening=d['opening']
  assert opening['title']==b['startScreen']['startScreenTitle'] and opening['button']==b['l10n']['startScreenButtonText']
  paragraphs=re.findall('<p>(.*?)</p>',b['startScreen']['startScreenSubtitle'])
  assert [html.unescape(re.sub('<[^>]+>','',a)) for a in paragraphs]==[opening['challenge'],opening['purpose'],*[' '.join(step) for step in opening['steps']],opening['note']]
  nodes=b['content']
  presentations=[k for k,row in enumerate(nodes) if 'CoursePresentation' in row['type']['library']]
  assert len(presentations)==34 and len(nodes)==42
  edges={}
  for k,row in enumerate(nodes):
   v=row['type']['params']
   if k not in presentations:
    opts=v['branchingQuestion']['alternatives']
    edges[k]=[o['nextContentId'] for o in opts]
    assert [o['text'] for o in opts]==[a for a,_ in s[presentations.index(k-1)][3]]
    continue
   edges[k]=[row['nextContentId']]
   i=presentations.index(k)
   el=[e['action'] for e in v['presentation']['slides'][0]['elements']]
   def params(name):return [e['params'] for e in el if e['library'].split()[0]=='H5P.'+name]
   if i==33:
    assert row['proceedButtonText']=='Finish' and edges[k]==[-1]
    a=params('Audio')[0]
    assert a['autoplay'] and a['controls'] and a['playerMode']=='full'
    assert a['files'][0]['path']=='audios/closing.mp3'
    assert params('Image')[0]['file']['path']=='images/celebration.png'
    assert z.read('content/images/celebration.png')==(dist/d['closing']['art']).read_bytes()
    assert z.read('content/audios/closing.mp3')==(dist/d['closing']['audio']).read_bytes()
    assert all(lines[f'closing-{j}'][0]==v for j,v in enumerate(d['closing']['transcript']))
    recap=[html.unescape(re.sub('<[^>]*>','',p['text'])) for p in params('AdvancedText')]
    assert 'Journey complete' in recap and d['completion'] in recap
    assert all(k in recap and v in recap for k,v in d['recap'])
    continue
   if i==0:assert params('Audio')[0]['controls'] and params('Audio')[0]['autoplay'] and params('Audio')[0]['playerMode']=='full'
   f=params('Audio')[0]['files'][0]['path']
   assert f==f'audios/visit-v3-{i}.mp3'
   assert z.read('content/'+f)==(dist/Path(f).name).read_bytes()
   for p in params('Image'):
    assert p['file']['path']==f'images/{s[i][0]}.jpg' and z.read('content/'+p['file']['path'])
   text=[html.unescape(re.sub('<[^>]*>','',a['text'].replace('<br/>','\n'))) for a in params('AdvancedText')]
   assert s[i][2] in text and s[i][1].replace('<br>',' ') in text
   for j,part in enumerate(s[i][2].splitlines()):assert part.split(' · ')[-1]==lines[f'{i}-{j}'][0]
   for r in d['facts'].get(str(i),[]):assert all(c in text for c in r.split('|'))
   if i in (1,4):assert len(params('ExportableTextArea'))==2 and v['override']['activeSurface']
   if i==5:
    q=params('MultiChoice')[0]
    assert [e['correct'] for e in q['answers']]==[True,True,False] and q['overallFeedback'][0]['feedback'].startswith('Hint:')
   if i==32:assert row['proceedButtonText']==s[32][3][0][0] and edges[k]==[presentations[33]]
  pathsH=routes(0,edges,41)
  assert [tuple(presentations.index(k) for k in t if k in presentations) for t in pathsH]==[t+(33,) for t in paths]
  print(path.name,len(pathsH),'paths ending at Finish, 34 narrated scenes including the team recap verified')
print('Narrated screens per route:',1+min(map(len,paths)),1+max(map(len,paths)))
