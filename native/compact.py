from zipfile import ZipFile, ZIP_DEFLATED
from pathlib import Path
import subprocess as sp
from concurrent.futures import ThreadPoolExecutor
from tempfile import TemporaryDirectory
base=Path('dist/downloads')
def shrink(item):
 k,b=item
 if k.endswith('.jpg'):
  b=sp.run(['ffmpeg','-v','error','-threads','1','-filter_threads','1','-i','pipe:0','-vf','scale=420:420','-q:v','6','-threads','1','-f','mjpeg','pipe:1'],input=b,stdout=sp.PIPE,check=True).stdout
 if k.endswith('.mp4'):
  with TemporaryDirectory() as d:
   p=Path(d)/'file.mp4';p.write_bytes(b)
   out=Path(d)/'out.mp4'
   sp.run(['ffmpeg','-v','error','-i',str(p),'-c:v','copy','-c:a','aac','-b:a','48k','-ac','1','-ar','32000','-movflags','+faststart',str(out)],check=True)
   b=out.read_bytes()
 if k.endswith('content.json'):
  import json
  x=json.loads(b)
  for slide in x['presentation']['slides']:
   slide['elements'][0]['action']['params']['visuals']['poster'].update(width=420,height=420)
  b=json.dumps(x,ensure_ascii=False).encode()
 return k,b
with ZipFile(base/'Patient_Journey_HVP_Content_Only.h5p') as inp,ZipFile(base/'Patient_Journey_Moodle.h5p','w',ZIP_DEFLATED) as out,ThreadPoolExecutor(max_workers=3) as pool:
 for k,b in pool.map(shrink,[(k,inp.read(k)) for k in inp.namelist()]):out.writestr(k,b)
