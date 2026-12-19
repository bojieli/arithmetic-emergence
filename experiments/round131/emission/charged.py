from pathlib import Path
import sys
sys.path.insert(0,str(Path('../refined').resolve()))
from config import *
sys.path.insert(0,str(Path("../refined").resolve()))
import os
base=Path.cwd()
os.chdir(base.parent/"refined")
from analyze import measure
os.chdir(base)
from array import array
from math import sqrt
import json
names=('full1','blend1','full2','blend2')
def args(key):
 side,mir,blend,ref,g,a=params(key)
 print(side,mir,blend,ref)
 _,_,ar,ai,ac=mode(1,False,ref)
 _,_,br,bi,bc=mode(2,False,ref)
 args=[]
 for r in (0,1):
  _,_,re,im,_=mode(2,r,ref)
  args.extend([150*ref,3,1,r,5,re,im])
 print(280*ref,2,a,g,.01,ar,ai,br,bi,*ac,*bc,*args)
def read(key):
 _,_,blend,ref,_,a=params(key)
 logs=[tuple(map(float,l.split()[1:])) for l in Path(key+'.log').read_text().splitlines() if l.startswith('trial ')]
 assert logs==[(150*ref,3,1,r,5) for r in (0,1)]
 q=json.loads(Path('../refined/'+key+'.json').read_text())
 out={}
 with open(key+'.bin','rb') as f:
  for r,branch in enumerate(('lower','upper')):
   v=array('d')
   v.fromfile(f,(40*ref+2)*11)
   if sys.byteorder!='little':v.byteswap()
   rows=[v[t*11:t*11+11] for t in range(40*ref+2)]
   c=measure(rows,a,ref,blend,r)
   full,neutral,free=[q[branch+s] for s in ('','neutral','free')]
   p={}
   for k in ('dv','dx','gradient_ratio'):
    missing=full[k]-neutral[k]
    predicted=missing+free[k]
    p[k]=dict(charged=c[k],prediction=predicted,charged_fraction=c[k]/full[k],missing_fraction=missing/full[k],
             error_over_full=(c[k]-predicted)/full[k],error_over_missing=(c[k]-predicted)/missing)
   def trace(u):return [v-u['v'][0] for v in u['v']]
   v,n,g,b=map(trace,(full,neutral,free,c))
   err=sum((j-k-l+m)**2 for j,k,l,m in zip(v,n,b,g))
   p['trace']=sqrt(err/sum(j*j for j in v))
   p['continuity']=c['continuity']
   p['charge_drift']=c['drift']
   print(key,branch,p['dv']['charged_fraction'],p['dv']['error_over_missing'],p['trace'])
   out[branch]=p
  assert not f.read()
 return out
if __name__=='__main__':
 if len(sys.argv)>1:args(sys.argv[1])
 else:Path('summary.json').write_text(json.dumps({key:read(key) for key in names},indent=1))
