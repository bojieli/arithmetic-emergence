import subprocess as sp
from concurrent.futures import ThreadPoolExecutor
tasks=[]
for h,dt in [(.5,.1),(.25,.05)]:
 for b in [1.0,1.2]:
  for eps in [.05,.01]:
   tasks.append((f'probe_{b}_{h}_{eps}',['./probe',str(h),str(dt),str(eps),f'init{b}_{h}_0.bin','200','4000']))
for b in [1.0,1.2]:
 for rule,edge in [(0,200),(0,400),(1,200)]:
  tasks.append((f'long_{b}_{rule}_{edge}',['./radial','.5','.05',str(rule),f'init{b}_0.5_0.bin',str(edge),'20000']))
def work(t):
 name,cmd=t
 with open(name+'.txt','w') as f:sp.run(cmd,stdout=f,check=True)
 print(name,flush=True)
with ThreadPoolExecutor(8) as pool:list(pool.map(work,tasks))
