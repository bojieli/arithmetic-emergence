import sys,json
from pathlib import Path
from math import *
sys.path.insert(0,str(Path('../../round119/delayed').resolve()))
from cases import K,e,fp,design
keys=('main','large','small','reverse','half')
zs=[8,14,18,20,22,26,32]
bs=list(range(-34,35,2))
def params(key):
 return {'large':1000,'small':600}.get(key,800),(.025 if key=='half' else .05),(-.032 if key=='reverse' else .032)
def rows(key):
 assert key in keys
 out=[]
 for width in ([3,2,4] if key=='main' else [3]):
  for m in ([0,1,4] if key=='main' else [0,1]):
   for sign in (1,-1):out.append((width,m,sign,1.))
 return out
if __name__=='__main__':
 key=sys.argv[1];n,a,g=params(key)
 _,_,ar,ai,ac=design(1,False)
 trials=rows(key)
 print(n)
 print(200,len(trials),a,g,ar,ai,*ac,*[v for r in trials for v in r])
