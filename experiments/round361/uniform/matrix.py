from itertools import product
from concurrent.futures import ThreadPoolExecutor
import subprocess,sys
m=[]
for a,b in product([-1,0,1],repeat=2):
 for r,tw in [(1,1),(2,1),(1,0)]:
  if (r,tw)!=(1,1) and (a,b) not in [(1,1),(1,-1),(0,-1)]:continue
  for phase in [0,1]:
   for n,eps in [(120,.01),(240,.01),(240,.005)]:
    m.append((a,b,r,tw,phase,n,eps,int(n==240 and eps==.005)))
def check(args):
 out=subprocess.check_output(['./sim',*map(str,args)],text=True)
 assert len(out.split())==13
 open('panel/'+'_'.join(map(str,args)), 'w').write(out)
 return out
with ThreadPoolExecutor(max_workers=12) as pool:
 for line in pool.map(check,m): print(line,end='',flush=True)
