from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
Path('stabledata').mkdir(exist_ok=True)
def run(x):
 u,b,d,t=x
 with open('stabledata/'+'_'.join(map(str,x)),'wb') as out:
  subprocess.run(['./stable',str(u),str(d),'1',str(t),'1','70','0',str(b)],stdout=out,check=True)
jobs=[(u,b,2**j,.05) for u in [0,1] for b in [0,.01,.1,.5,1] for j in range(9)]
jobs+=[(u,b,d,.025) for u in [0,1] for b in [.1,1] for d in [1,256]]
with ThreadPoolExecutor(3) as p:list(p.map(run,jobs))
