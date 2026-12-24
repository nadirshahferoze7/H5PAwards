"""Keep each original animation and start voice and picture together after the native transition."""
from pathlib import Path
from subprocess import run
from concurrent.futures import ThreadPoolExecutor
out=Path('revision/media')
out.mkdir(exist_ok=True)
def clip(i):
    src=Path('dist/nursing-station.mp4' if i==2 else f'dist/motion/{i}.mp4')
    run(['ffmpeg','-v','error','-y','-i',str(src),'-map','0:v:0','-map','0:a:0','-c:v','copy','-bsf:v',r'setts=pts=PTS+if(eq(N\,0)\,0\,0.52/TB):dts=DTS+if(eq(N\,0)\,0\,0.52/TB)','-af','asetpts=PTS-STARTPTS,adelay=520:all=1','-c:a','aac','-ar','32000','-ac','1','-b:a','48k','-movflags','+faststart',str(out/f'{i}.mp4')],check=True)
with ThreadPoolExecutor(3) as pool:list(pool.map(clip,range(34)))
