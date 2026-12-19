from array import array
from math import sqrt,pi,isfinite,fsum
from pathlib import Path
import json,sys
def band(d,i,reference,low):
 samples=[]
 for j in (1,2,3):
  h=.2*sqrt(j)
  for k in range(1,121):
   x=h*k
   if low-1e-9<=x<=1.5*low+1e-9:
    samples.append(((j-1)*122+k,4*pi*1.01*x*x/(2*h)))
 err=[]
 drop=0.
 for t in range(768):
  a=(i*768+t)*366
  b=(reference*768+t)*366
  row=[(d[a+k-1]-d[a+k+1])*w-1 for k,w in samples]
  diff=[((d[a+k-1]-d[a+k+1])-(d[b+k-1]-d[b+k+1]))*w for k,w in samples]
  assert all(isfinite(v) for v in row+diff)
  err.append(sqrt(fsum(v*v for v in row)/len(samples)))
  drop=max(drop,max(map(abs,diff)))
 return dict(peak=max(err),windows=[max(err[j:j+256]) for j in range(0,768,256)],delta=drop)
out=[]
for n in map(int,sys.argv[1:] or (400,600)):
 d=array('d')
 with open(f'{n}.bin','rb') as f:
  d.fromfile(f,768*6*366)
  assert not f.read()
 if sys.byteorder!='little':d.byteswap()
 means={};flags={}
 for line in Path(f'{n}.log').read_text().splitlines():
  if line.startswith('mean '):
   _,a,p,r,t,x=line.split()
   assert r=='2448' and isfinite(float(x))
   means.setdefault((int(a),int(p)),{})[int(t)]=float(x)
  if line.startswith('flag '):
   _,a,p,w=line.split()
   flags[int(a),int(p)]=int(w)
 for j,order in enumerate((2,3)):
  for k,ppm in enumerate((-1000,0,1000)):
   i=j*3+k
   curve=means[order,ppm]
   assert list(curve)==list(range(32,24576+2449,32))
   peak=max(map(abs,curve.values()))
   bands=[band(d,i,j*3+1,b) for b in (8,16)]
   ratio=peak/max(map(abs,means[2,ppm].values()))
   flag=flags[order,ppm]
   shift=max(b['delta'] for b in bands)
   passed=peak<.001 and max(b['peak'] for b in bands)<.007 and shift<(.001 if order==2 else .0001) and (ppm!=0 or order==2 or ratio<.05)
   print(n,order,ppm,flag,peak,[b['peak'] for b in bands],shift,ratio,passed)
   out.append(dict(n=n,order=order,ppm=ppm,flag=flag,peak=peak,bands=bands,shift=shift,ratio=ratio,passed=passed))
Path('results.json').write_text(json.dumps(out,indent=1))
