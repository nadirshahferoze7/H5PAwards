"""Render the four-act clips. Run from the project root. Python handles audio timing and batch jobs only."""
import sys,subprocess as sp,numpy as np,json,os
from pathlib import Path
from tempfile import TemporaryDirectory
os.chdir(Path(__file__).resolve().parents[1])
D=Path('dist'); folder=D/'motion';folder.mkdir(exist_ok=True)
story=json.loads(Path('storyboard.json').read_text())
def run(*args): sp.run(list(map(str,args)),check=True)
ff=['ffmpeg','-nostdin','-v','error','-threads','2','-filter_threads','2','-y']
def speech(audio):
 raw=np.frombuffer(sp.check_output(ff+['-i',str(audio),'-ar','24000','-ac','1','-f','s16le','-']),dtype='<i2').astype('f')/32768
 frames=(len(raw)+999)//1000+14
 x=np.pad(raw,(700,frames*1000-len(raw)+700))
 win=np.lib.stride_tricks.sliding_window_view(x,2000)[::1000][:frames]
 spec=abs(np.fft.rfft(win*np.hanning(2000),axis=1))**2
 rms=np.sqrt(np.mean(win**2,axis=1))
 low=np.sqrt(spec[:,10:92].sum(axis=1))
 mid=np.sqrt(spec[:,92:265].sum(axis=1))
 hiss=np.sqrt(spec[:,265:].sum(axis=1))
 def norm(v):return np.clip(v/(np.quantile(v,.93)+1e-7),0,1)
 voice=norm(low+.47*mid)
 gape=(.87*voice**.74+.11*norm(hiss))*np.minimum(1,rms/.011)
 roundness=np.clip((low-1.6*mid-2*hiss)/(low+mid+hiss+.2),-.7,1)*norm(rms)
 teeth=np.minimum(1,.33*norm(low)+.7*norm(mid)+norm(hiss))
 def smooth(x):return np.convolve(x,[.16,.68,.16],'same')
 return np.stack(list(map(smooth,[gape,roundness,teeth])),axis=1).astype('<f4')
def render(i):
 if i==2:return
 file=D/('briefing.mp3' if i==0 else 'closing.mp3' if i==33 else f'visit-v3-{i}.mp3')
 art='celebration.png' if i==33 else str(story['s'][i][0])+'.jpg'
 cues=speech(file); cues.tofile(tmp/'cue')
 out=folder/f'{i}.mp4'
 nurse=i in (3,4,18,25,31)
 args=['-f','rawvideo','-pix_fmt','rgba' if nurse else 'bgra','-s','600x600','-framerate','24','-i','pipe:0']
 if nurse:
  cmd=[tmp/'nurse',tmp/'art.rgb','0',str(len(cues)),tmp/'cue']
  args+=['-framerate','24','-loop','1','-i','v5/station.png','-i',file,'-filter_complex','[1:v]scale=600:600:flags=lanczos[bg];[bg][0:v]overlay=format=rgb:shortest=1[v]','-map','[v]','-map','2:a']
 else:
  run(*ff,'-i',D/art,'-vf',framing(i),'-frames:v','1','-f','rawvideo','-pix_fmt','bgra',tmp/'bg')
  cmd=[tmp/'animate',str(i),tmp/'cue',tmp/'bg']
  args+=['-i',file,'-map','0:v','-map','1:a']
 with sp.Popen(cmd,stdout=sp.PIPE) as p:
  sp.run(ff+args+['-af','apad','-t',str(len(cues)/24),'-c:v','libx264','-crf','18' if i in (1,11,14,17,19,20,26) else '22','-preset','veryfast','-pix_fmt','yuv420p','-g','480','-sc_threshold','0','-threads','3','-c:a','aac','-ar','48000','-b:a','80k','-movflags','+faststart',str(tmp/'clip.mp4')],stdin=p.stdout,check=True)
  if p.wait():raise RuntimeError('render failed')
 run(*ff,'-i',tmp/'clip.mp4','-frames:v','1','-q:v',3,folder/f'{i}.jpg')
 (tmp/'clip.mp4').replace(out)
 print(i,art,len(cues),out.stat().st_size,flush=True)
def framing(i):
 x={1:362,17:362,26:362,29:362,30:362,14:306,19:342,20:342,22:342}
 if i in x:return f'format=rgb24,crop=400:400:{x[i]}:0,scale=600:600:flags=lanczos'
 return 'crop=ih:ih:iw-ih:0,scale=600:600:flags=lanczos'
if __name__=='__main__':
 ids=list(map(int,sys.argv[1:])) or list(range(34))
 with TemporaryDirectory(dir=folder) as t:
  tmp=Path(t)
  if {3,4,18,25,31}.intersection(ids):
   run('g++','-std=c++17','-O3','-ffast-math','-fopenmp','-DDIALOGUE','v5/perform.cpp','-o',tmp/'nurse')
   run(*ff,'-i',D/'2.jpg','-vf','scale=3048:2024:flags=lanczos','-f','rawvideo','-pix_fmt','rgb24',tmp/'art.rgb')
  if set(ids)-{2,3,4,18,25,31}:run('g++','-std=c++17','-O3','-ffast-math','v5/animate.cpp','-l:libcairo.so.2','-o',tmp/'animate')
  for i in ids:render(i)
