from theory import *
from math import asinh
from pathlib import Path
import subprocess as sp,tempfile,json,cmath
rows=[]
for n,l in ((3,1),(3,3),(4,2)):
 a,b,g=coefficients(n,l)
 a1,b1,_=coefficients(n+1,l)
 for ppm in ((10000,-10000,7000,-7000) if n==3 else (10000,-10000)):
  e=ppm*1e-6
  rate=g*abs(e)**n
  m=round(8/rate)
  center=theta*l*.5+(b*l*.5-a)*e**n
  target=center+(b1*l*.5-a1)*e**(n+1)
  def add(lam,N=None):
   def pred(t):
    k=angle(lam)-t
    s=complex(rate**2-k**2)**.5
    return asinh(abs(rate*cmath.sinh(m*s)/s))
   rows.append(dict(ppm=ppm,n=n,l=l,N=N,offset=(angle(lam)-target)/rate,lam=lam,m=m,leading=pred(center),forecast=pred(target)))
  for t in (-1.5,-.5,0,.5,1.5):add(inverse(target+t*rate))
  if abs(ppm)==10000 and n==3:
   for N in ((3670,3680,3690) if l==1 else (4900,4910,4920)):add(spatial(N if l==1 else N/4),N)
inp=''
for r in rows:
 z=basis(r['lam'])
 inp+=f"{r['ppm']*1e-6} {r['lam']} {z.real} {z.imag} {r['m']} {r['n']}\n"
with tempfile.TemporaryDirectory() as tmp:
 p=tmp+'/tangent'
 sp.run(['c++','-std=c++17','-O3','tangent.cpp','-o',p],check=True)
 raw=sp.check_output([p],input=inp,text=True).splitlines()
assert len(raw)==len(rows)
for r,v in zip(rows,raw):
 gain,peak,dist=map(float,v.split())
 assert dist<2
 r.update(gain=gain,peak=peak,disp=dist,error=abs(gain-r['forecast'])/8,leading_error=abs(gain-r['leading'])/8)
 if r['N']:print(r['ppm'],r['l'],r['N'],gain,peak,dist)
for n,l in ((3,1),(3,3),(4,2)):
 sel=[r for r in rows if r['n']==n and r['l']==l and not r['N']]
 print(n,l,max(r['leading_error'] for r in sel),max(r['error'] for r in sel))
Path('results.json').write_text(json.dumps(rows,indent=1))
