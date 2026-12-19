import subprocess as sp
from concurrent.futures import ThreadPoolExecutor
tasks=[]
for name,h,dt,edge,rule in [('base',1.,.05,400,0),('time',1.,.025,400,0),('far',1.,.05,800,0),('fine',.5,.05,400,0),('rev',1.,.05,400,1)]:
 for w in [.407,.4085,.4089,.410,.412,.414]:
  tasks.append((f'{name}_{w}',['./weak',str(h),str(dt),str(rule),f'i{w}_{h}.bin',str(edge),'15000']))
def run(t):
 name,cmd=t
 with open(name+'.txt','w') as f:sp.run(cmd,stdout=f,check=True)
 print(name,flush=True)
with ThreadPoolExecutor(8) as pool:list(pool.map(run,tasks))
