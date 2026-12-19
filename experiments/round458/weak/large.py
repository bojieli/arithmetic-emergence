import subprocess as sp
from concurrent.futures import ThreadPoolExecutor
tasks=[]
for name,h,dt,rule in [('distant',1.,.05,0),('refine',1.,.025,0),('control',1.,.05,1)]:
 for w in ([.414] if rule else [.414,.407,.4085,.4089,.410,.412]):
  tasks.append((f'{name}_{w}',['./large',str(h),str(dt),str(rule),f'i{w}_{h}.bin','800','40000']))
def run(t):
 name,cmd=t
 with open(name+'.txt','w') as f:sp.run(cmd,stdout=f,check=True)
 print(name,flush=True)
with ThreadPoolExecutor(6) as pool:list(pool.map(run,tasks))
