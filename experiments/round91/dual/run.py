from pathlib import Path
from math import tau
from cmath import phase
import json,tempfile,subprocess as sp
with tempfile.TemporaryDirectory() as tmp:
 p=tmp+'/dual'
 sp.run(['c++','-std=c++17','-O3','dual.cpp','-o',p],check=True)
 rows=[list(map(float,l.split())) for l in sp.check_output([p],text=True).splitlines()]
assert len(rows)==1600
ref=json.loads(Path('../../round90/mixing/results.json').read_text())
out=[]
for law,beta in ((0,1.),(1,-.9932388495541742)):
 ctrl=next(x for x in ref if x['law']==law and x['ppm']==0)
 mags=[]
 for k in range(1,65):
  group=[]
  for a,b,t,x,y,z,w in rows:
   if t!=k:continue
   v=(complex(x,y)+beta*complex(z,w))*1e-4
   r=next(c for c in ctrl['readings'] if c['a']==a and c['b']==b)
   pred=3*round(phase(v*v)*5/tau)%5
   group.append(dict(a=int(a),b=int(b),mag=abs(v),ok=pred==(a*b)%5,error=abs(abs(v)/r['amp']-1) if k==20 else None))
  mags.append(dict(t=k,minimum=min(v['mag'] for v in group),maximum=max(v['mag'] for v in group),hits=sum(v['ok'] and v['mag']>1e-9 for v in group),error=max(v['error'] for v in group) if k==20 else None))
 pick=max((v for v in mags if v['t']%8==0),key=lambda x:x['minimum'])
 print(law,mags[19],pick)
 out.append(dict(law=law,at20=mags[19],pick=pick,all=mags))
Path('results.json').write_text(json.dumps(out,indent=1))
