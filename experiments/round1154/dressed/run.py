import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
def run(x):
 u,w,d,b,sign,t=x
 out=subprocess.check_output(['./dress',*map(str,[u,d,1,t,1,w,0,b,sign])])
 a,z,c=np.frombuffer(out).reshape(-1,3).T
 assert len(a)==1+round(100/t)
 raw=a+z;norm=abs(a[0])+abs(z[0])
 def peak(v):return max(abs(v-v[0]))/norm
 return (*x,peak(raw),peak(raw+c),peak(raw)/peak(raw+c))
if __name__=='__main__':
 jobs=[(u,70,d,b,sign,.05) for u in [0,1] for d in [1,8,64] for b in [.1,.5,1] for sign in [1,-1]]
 jobs += [(u,w,8,1,sign,.05) for u in [0,1] for w in [35,140] for sign in [1,-1]]
 jobs += [(u,70,8,1,sign,.025) for u in [0,1] for sign in [1,-1]]
 with ThreadPoolExecutor(3) as pool:
  for row in pool.map(run,jobs): print(*row)
