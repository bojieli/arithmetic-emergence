from concurrent.futures import ThreadPoolExecutor
import subprocess as sp,numpy as np
tasks=[]
for w in [.394591845,.4089,.412]:
 x=np.fromfile(f'd_fine_{w}_4_1_0.05_200_15000.bin')
 q,p=x[2:].reshape(2,1002,25)
 r=np.arange(1000,1402)
 q=np.r_[q[:1000],q[999:1000]*(999/r[:,None])]
 p=np.r_[p[:1000],np.zeros((402,25))]
 np.r_[w,0,q.ravel(),p.ravel()].tofile(f'i{w}.bin')
for edge,dt in [(800,.05),(800,.025),(1200,.05)]:
 for w in [.394591845,.4089,.412]:
  tasks.append((f'r{w}_{edge}_{dt}',['./run','1',str(dt),'0',f'i{w}.bin',str(edge),'100000']))
def go(t):
 name,cmd=t
 with open(name+'.txt','w') as f:sp.run(cmd,stdout=f,check=True)
 print(name,flush=True)
with ThreadPoolExecutor(8) as p:list(p.map(go,tasks))
