from theory import *
from math import asinh,sinh
from pathlib import Path
import subprocess as sp,tempfile,json
rows=[]
for ppm in (1000,-1000,2000,-2000,3000,-3000,4000,-4000,2498,-2498):
 e=(ppm*1e-6)**2
 rate=g*e
 n=round(8/rate)
 target=theta+(beta-alpha)*e
 def add(l,order,N=None):
  k=angle(l)-target
  s=complex(rate**2-k**2)**.5
  import cmath
  pred=asinh(abs(rate*cmath.sinh(n*s)/s)) if order==2 else 0.
  rows.append(dict(ppm=ppm,order=order,N=N,offset=k/rate,lam=l,m=n,forecast=pred))
 if abs(ppm)==2498:
  for order in (2,3):
   for N in (1840,1850,1860,3680):add(spatial(N),order,N)
 else:
  for t in (-1.5,-.5,0,.5,1.5):add(inverse(target+t*rate),2)
inp=''
for r in rows:
 z=basis(r['lam'])
 inp+=f"{r['ppm']*1e-6} {r['lam']} {z.real} {z.imag} {r['m']} {r['order']}\n"
with tempfile.TemporaryDirectory() as tmp:
 p=tmp+'/tangent'
 sp.run(['c++','-std=c++17','-O3','tangent.cpp','-o',p],check=True)
 raw=sp.check_output([p],input=inp,text=True).splitlines()
assert len(raw)==len(rows)
for r,v in zip(rows,raw):
 gain,peak,dist=map(float,v.split())
 assert dist<2
 r.update(gain=gain,peak=peak,disp=dist,error=abs(gain-r['forecast'])/8)
 if r['N']:print(r['ppm'],r['order'],r['N'],gain,peak,dist)
for p in (1000,2000,3000,4000):
 print(p,max(r['error'] for r in rows if abs(r['ppm'])==p))
Path('results.json').write_text(json.dumps(dict(alpha=alpha,beta=beta,g=g,theta=theta,rows=rows),indent=1))
