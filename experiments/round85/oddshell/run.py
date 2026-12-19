from array import array
from pathlib import Path
from math import pi,sqrt,isfinite
import sys,json
def rms(e):return sqrt(sum(x*x for x in e)/len(e))
def gradient(d,case,low):
 samples=[]
 for j in (1,2,3):
  h=.2*sqrt(j)
  for i in range(1,121):
   x=h*i
   if low-1e-9<=x<=1.5*low+1e-9:
    samples.append(((j-1)*122+i,4*pi*1.01*x*x/(2*h)))
 err=[]
 for k in range(3072):
  start=(case*3072+k)*366
  e=[(d[start+i-1]-d[start+i+1])*factor-1 for i,factor in samples]
  err.append(rms(e))
 assert all(map(isfinite,err))
 return dict(n=len(samples),peak=max(err),tails=[max(err[i+768:i+1024]) for i in (0,1024,2048)])
out=[]
for n in map(int,sys.argv[1:] or (400,600)):
 d=array('d')
 with open(f'{n}.bin','rb') as f:
  d.fromfile(f,366*3072*3)
  assert not f.read()
 if sys.byteorder!='little':d.byteswap()
 baseline=json.loads(Path('../../round84/shellseed/results.json').read_text())
 for i,p in enumerate((-1000,0,1000)):
  ref=next(v['bands'] for v in baseline if v['n']==n and v['ppm']==p)
  bands=[gradient(d,i,k) for k in (8,16)]
  peak=max(band['tails'][-1] for band in bands)
  ratio=bands[1]['tails'][-1]/ref[1]['tails'][-1]
  passed=(peak<.04 and ratio<=.5) if p else peak<.007
  print(n,p,[x['tails'] for x in bands],ratio,passed)
  out.append(dict(n=n,ppm=p,passed=passed,ratio=ratio,reference=ref,bands=bands))
Path('results.json').write_text(json.dumps(out,indent=1))
