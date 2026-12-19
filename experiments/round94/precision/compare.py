from array import array
from pathlib import Path
import json,sys,math,subprocess,tempfile
with tempfile.TemporaryDirectory() as tmp:
 p=tmp+'/budget'
 subprocess.run(['c++','-std=c++17','-O3','budget.cpp','-o',p],check=True)
 rows=[list(map(float,x.split())) for x in subprocess.check_output([p],text=True).splitlines()]
 V=max(x[4] for x in rows)
 W=max(x[5] for x in rows)
 print('component peaks',V,W,'sum bound',.5*V+.05*W)
old=json.loads(Path('../../round92/filtered/results.json').read_text())
out=[]
for n in map(int,sys.argv[1:] or (400,500,600)):
 d=array('d')
 with open(f'{n}.bin','rb') as f:d.fromfile(f,108*45*488)
 if sys.byteorder!='little':d.byteswap()
 for i,p in enumerate((0,-1000,1000)):
  ref=next(r for r in old if r['method']=='tensor' and r['n']==n and r['ppm']==p and r['t']==40)
  ratios=[]
  for j,m in enumerate(ref['rows']):
   if min(m['a'],m['b'])<0:continue
   off=488*(45*(36*i+j)+44)
   z=sum(complex(d[k],d[k+1])**2 for k in range(off+366,off+488,2))/61
   ratios.append(math.sqrt(abs(z))/m['amp'])
  print(n,p,min(ratios),max(ratios))
  out.append(dict(n=n,ppm=p,ratios=ratios))
Path('compare.json').write_text(json.dumps(dict(A=V,B=W,tests=out),indent=1))
