import json,sys
from pathlib import Path
D=json.loads(Path('predict.json').read_text())
settings=[(0,.01)]+[(1,s*a) for a in (.001,.01,.1) for s in (1,-1)]
tags=['01234','01214']
def plan():
 for j,pair in enumerate(D['profiles']):
  for i,k in enumerate(tags):
   for nl,amp in settings:
    yield k,amp,nl,j,pair[i]
if __name__=='__main__':
 d=int(sys.argv[1]);print(600*d,d)
 for k,amp,nl,j,p in plan():print(k,amp,nl,j,*p)
