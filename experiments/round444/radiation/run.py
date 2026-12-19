import subprocess as sp
from concurrent.futures import ThreadPoolExecutor
tasks=[]
def task(name,b,h,dt,rule,edge,end,*args):
    tasks.append((name,['./radial',str(h),str(dt),str(rule),f'init{b}_{h}_0.bin',str(edge),str(end),*map(str,args)]))
for edge in [200,-200]:
 for m in [0,.36]:
  for k in [.15,.7]:task(f'cal_{m}_{k}_{edge}',1.0,.5,.1,0,edge,1200,m,k)
for test,h,dt,edge in [('base',.5,.1,200),('wide',.5,.1,400),('time',.5,.05,200),('fine',.25,.05,200)]:
 for b in [1.0,1.2]:
  for rule in [0,1]:task(f'{"rev" if rule else "orig"}_{b}_{test}',b,h,dt,rule,edge,4000)
def work(t):
 name,cmd=t
 with open(name+'.txt','w') as f:sp.run(cmd,stdout=f,check=True)
 print(name,flush=True)
with ThreadPoolExecutor(8) as pool:list(pool.map(work,tasks))
