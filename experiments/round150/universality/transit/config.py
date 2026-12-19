from pathlib import Path
import sys,json
from math import *
sys.path.insert(0,str(Path('../../../round119/delayed').resolve()))
from cases import K,e,fp,design
keys=('main','large','halfsource','reverse','off','weak')
def params(key):
 assert key in keys
 return (800 if key=='large' else 600),(.025 if key=='halfsource' else .05),{'weak':.001,'reverse':-.032,'off':0.}.get(key,.032)
def rows(key):
 modes=[0,1,2,3,4,5] if key=='main' else [0,1]
 distances=[40,32,48] if key=='main' else [40]
 out=[]
 for dist in distances:
  for m in modes:
   if dist!=40 and m>1:continue
   for s in (1,-1,0):out.append((dist,m,s,1.))
  if key=='main' and dist==40:
   for m in (0,1):
    for s in (1,-1):out.append((dist,m,s,.5))
 return out
if __name__=='__main__':
 key=sys.argv[1];n,a,g=params(key)
 _,_,ar,ai,ac=design(1,False)
 trials=rows(key)
 print(n)
 print(200,len(trials),a,g,ar,ai,*ac,*[v for r in trials for v in r])
