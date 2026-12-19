from pathlib import Path
from array import array
from math import log,pi,cos,sqrt
from statistics import mean
import json,sys
h=.19671567867310397
out=[]
for N in (400,600):
 d={}
 for l in Path(str(N)+'.log').read_text().splitlines():
  if l.startswith('mean'):
   _,k,s,n,g=l.split()
   d[int(s),int(n)]=float(g)
 assert len(d)==1536
 m=N//2+1;L=m*3*8192
 sites=[5*x+i for x in [8,12,16,20,24] for i in [-1,1]]
 path=Path(str(N)+'.bin')
 if path.exists():
  a=array('d')
  with path.open('rb') as f:
   a.fromfile(f,3*L)
   assert not f.read()
  if sys.byteorder!='little':a.byteswap()
  subset=array('d',(a[k*L+n*3*m+i] for k in [0,1] for n in range(8192) for i in sites))
  if sys.byteorder!='little':subset.byteswap()
  Path(str(N)+'.axial').write_bytes(subset.tobytes())
 z=array('d',Path(str(N)+'.axial').read_bytes())
 if sys.byteorder!='little':z.byteswap()
 x=y=0.;rows=[]
 for t in range(8192):
  u=[84.7944954564049,35.20767855410689,35.20767855410689,84.7944954564049][t%4]
  src=(1 if t>=32 else .5-.5*cos(pi*t/32))/(N*.2)**3
  x,y=2*x-y+h*h*((-.8+.2*log(u))*x+src),x
  n=t+1
  if n%16:continue
  obs=(d[1,n]-d[-1,n])/2
  def val(i):
   return mean((z[j]-z[j+81920])/2 for j in range((n-16)*10+sites.index(i),n*10,10))
  ratios=[(val(i-1)-val(i+1))/.4*4*pi*1.01*(.2*i)**2 for i in [40,60,80,100,120]]
  rows.append(dict(t=n,measured=obs,linear=x,rel=obs/x-1,grad_rms=sqrt(mean((v-1)**2 for v in ratios))))
 print(N,'crossings',*[next((r['t'] for r in rows if r['t']>256 and abs(r['rel'])>c),None) for c in [.01,.1]],'peak',max(abs(r['rel']) for r in rows[16:]))
 for t in (256,512,1024,2048,4096,8192):print(t,*[round(z,6) for z in list(rows[t//16-1].values())[1:]])
 out.append(dict(N=N,rows=rows))
Path('results.json').write_text(json.dumps(out,indent=1))
