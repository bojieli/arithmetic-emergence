import sys,json
from pathlib import Path
from math import *
sys.path.insert(0,str(Path('../../round119/delayed').resolve()))
from cases import K,e,fp,design
keys=('main','tiny','small','cell','wide','off','large')
offsets=dict(main=0.,tiny=1.e-5,small=.001,cell=.2,wide=2.,off=0.,large=0.)
radii=(4,8,12,16,20,24)
def params(key):
 return (800 if key=='large' else 600),.05,(0. if key=='off' else .032),offsets[key]
def rows(key):
 assert key in keys
 out=[]
 for m in ([0,1,4] if key in ('main','large') else [0,1] if key=='off' else [1]):
  for sign in (1,0,-1):out.append((40,m,sign,1.))
 return out
if __name__=='__main__':
 key=sys.argv[1];n,a,g,d=params(key)
 _,_,ar,ai,ac=design(1,False)
 trials=rows(key)
 print(n)
 print(200,len(trials),a,g,ar,ai,*ac,d,*[v for r in trials for v in r])
