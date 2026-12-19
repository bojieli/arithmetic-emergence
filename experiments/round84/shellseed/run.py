from array import array
from pathlib import Path
from math import pi,sqrt,isfinite
import sys,json
from forecast import rms,crossing,predict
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
 actual={}
 for line in Path(f'{n}.test.log').read_text().splitlines():
  if line.startswith('mean '):
   _,p,r,t,x=line.split()
   assert r=='2448' and isfinite(float(x))
   actual.setdefault(int(p),{})[int(t)]=float(x)
 pred=predict(n)
 assert json.dumps(pred,indent=1)==Path(f'{n}.forecast.json').read_text()
 for i,p in enumerate((-1000,0,1000)):
  y=actual[p]
  assert list(y)==list(range(32,24576+2449,32))
  z={t:x[0] for t,x in pred[p].items()}
  times=list(range(8192,12289,32))
  error=rms([y[t]-z[t] for t in times])
  size=rms([y[t] for t in times])
  ratio=error/size
  a,b=crossing(y),crossing(z)
  primary=(ratio<.1 and a is not None and b is not None and abs(a-b)<=128) if p else (error<1e-8 and max(map(abs,y.values()))<.001 and b is None)
  bands=[gradient(d,i,k) for k in (8,16)]
  peak=max(band['tails'][-1] for band in bands)
  secondary=peak>.03 if p else peak<.02
  print(n,p,'crossings',a,b,'RMS',size,'abs',error,'rel',ratio,'max mean',max(map(abs,y.values())),'bands',[x['tails'] for x in bands],primary,secondary)
  out.append(dict(n=n,ppm=p,primary=primary,secondary=secondary,crossing_actual=a,crossing_predicted=b,
   rms=size,error=error,ratio=ratio,mean_peak=max(map(abs,y.values())),bands=bands))
Path('results.json').write_text(json.dumps(out,indent=1))
