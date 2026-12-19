from theory import *
from pathlib import Path
import json,math,subprocess,tempfile
rows=[]
for p in [100,30,10,3]:
 g=rate*p*1e-6
 m=round(8/g)
 for s in [-1,1]:
  for n in [-1.5,-.5,0.,.5,1.5,3660,3670,3680,3690,3700,6000]:
   l=lam(target+n*g) if n<10 else spatial(n)
   a=(phi(l)-target)/g
   k=cmath.sqrt(1-a*a)
   pred=math.asinh(abs(cmath.sinh(k*m*g)/k)) if k else math.asinh(m*g)
   rows.append(dict(ppm=p*s,mode=n,lam=l,offset=a,blocks=m,pred=pred))
with tempfile.TemporaryDirectory() as d:
 subprocess.run(['c++','-std=c++17','-O3','tangent.cpp','-o',d+'/t'],check=True)
 req=''
 for r in rows:
  z=eig(r['lam'])
  req+=' '.join(map(str,[r['ppm']*1e-6,r['lam'],z.real,z.imag,r['blocks']]))+'\n'
 result=subprocess.check_output([d+'/t'],input=req,text=True)
 vals=list(map(float,result.split()))
 assert len(vals)==len(rows)
 for v,r in zip(vals,rows):r.update(observed=v,err=(v-r['pred'])/8)
for p in [100,30,10,3]:
 x=[r for r in rows if abs(r['ppm'])==p]
 print(p,'worst',max(abs(r['err']) for r in x if r['mode']<10))
 for s in [-1,1]:print([round(r['observed'],3) for r in x if r['ppm']==s*p])
Path('results.json').write_text(json.dumps(rows,indent=1))
