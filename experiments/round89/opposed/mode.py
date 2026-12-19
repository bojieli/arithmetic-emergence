from theory import *
from pathlib import Path
import subprocess as sp,tempfile,json
a=coefficients(1,1,1,0)[2]
b=coefficients(1,1,0,1)[2]
cut=1+(a/b).real
print(a,b,cut)
l=inverse(theta*.5)
z=basis(l)
rows=[];inp=''
for ppm in (3,-3,10,-10,30,-30,100,-100):
 e=ppm*1e-6
 m=round(8/(abs(a+b)*abs(e)))
 for r in (0,.5,1):
  pred=m*abs(e)*abs(a+(1-r*cut)*b)
  rows.append(dict(ppm=ppm,correction=r,ticks=m*8,predicted=pred))
  inp+=f"{e} {l} {z.real} {z.imag} {m} {r*cut}\n"
with tempfile.TemporaryDirectory() as tmp:
 p=tmp+'/tangent'
 sp.run(['c++','-std=c++17','-O3','tangent.cpp','-o',p],check=True)
 raw=sp.check_output([p],input=inp,text=True).splitlines()
assert len(raw)==len(rows)
for r,v in zip(rows,raw):
 gain,peak,dist=map(float,v.split())
 assert dist<2
 r.update(gain=gain,peak=peak,disp=dist,error=abs(gain-r['predicted']))
for k in (3,10,30,100):
 sel=[r for r in rows if abs(r['ppm'])==k]
 print(k,max(r['error'] for r in sel),[r['gain'] for r in sel])
Path('mode.json').write_text(json.dumps(dict(cut=cut,rows=rows),indent=1))
