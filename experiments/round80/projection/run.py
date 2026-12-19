from array import array
from math import sqrt,pi,log,cos,isfinite
from statistics import mean
from pathlib import Path
import sys,json
def tangent(ppm,lam=0):
 h=.19671567867310397
 u=v=84.7944954564049*(1+1e-6*ppm)
 x=y=1.
 trace=[]
 for n in range(24576):
  s=.1*log(u*u)
  x,y=2*x-y+h*h*x*(s-.8-lam),x
  u,v=2*u-v+h*h*u*(s-16),u
  if (n+1)%32==0:trace.append(x)
 return dict(final=trace[-1],peak=max(map(abs,trace)),per2048=[max(map(abs,trace[j:j+64])) for j in range(0,len(trace),64)])
def spatial(N):
 k=2*pi/N
 return .5*(1-cos(k))+2*(1-cos(5*k))
out=[]
for N in map(int,sys.argv[1:] or [400,600]):
 d=array('d');L=24576*6
 with open(f'{N}.bin','rb') as f:
  d.fromfile(f,L*3);assert not f.read()
 if sys.byteorder!='little':d.byteswap()
 g={}
 for l in Path(f'{N}.log').read_text().splitlines():
  if l.startswith('mean '):
   _,b,r,t,y,_=l.split()
   g.setdefault((int(b),int(r)),[]).append((int(t),float(y)))
 assert [b for b,r in g]==[-1000,0,1000]
 for idx,((b,r),y) in enumerate(g.items()):
  assert [t for t,x in y]==list(range(32,r+24577,32))
  assert all(isfinite(x) for t,x in y)
  err=[]
  for n in range(0,24576,8):
   def sample(i):return mean(d[idx*L+6*j+i] for j in range(n,n+8))
   vals=[(sample(2*i)-sample(2*i+1))/.4*4*pi*1.01*a*a for i,a in enumerate((8,10,12))]
   err.append((r+n+8,sqrt(mean((x-1)**2 for x in vals))))
  assert all(isfinite(x) for t,x in err)
  tail=[max(x for t,x in err[j+192:j+256]) for j in range(0,len(err),256)]
  gt=next((t for t,x in err[256:] if x>.02),None)
  mt=next((t for t,x in y if abs(x)>.001),None)
  gm=max(err[256:],key=lambda p:p[1])
  mm=max(y,key=lambda p:abs(p[1]))
  un=tangent(b)
  sp=tangent(b,spatial(N))
  print(N,b,'mean',mt,mm,'RMS',gt,gm,'tail',[round(x*100,3) for x in tail],'tangent',un['final'],sp['peak'])
  out.append(dict(N=N,ppm=b,ramp=r,first_mean=mt,peak_mean=mm,first_post_gradient=gt,peak_post_gradient=gm,tail=tail,tangent=un,longest=sp))
Path('results.json').write_text(json.dumps(out,indent=1))
