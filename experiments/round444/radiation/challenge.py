import subprocess as sp
from concurrent.futures import ThreadPoolExecutor
tasks=[]
for b in [1.0,1.2]:
 for tag,h,dt,edge in [('step',.5,.025,200),('space',.25,.05,200),('far',.5,.05,800)]:
  tasks.append((f'long_{b}_{tag}',['./extended',str(h),str(dt),'0',f'init{b}_{h}_0.bin',str(edge),'20000']))
for b in [1.0,1.2]:
 tasks.append((f'probe_{b}_far_0.01',['./distant','.5','.025','.01',f'init{b}_0.5_0.bin','400','8000']))
for edge in [200,-200,800]:
 tasks.append((f'cal_slow_{edge}',['./extended','.5','.05','0','init1.0_0.5_0.bin',str(edge),'5000','.36','.15']))
def work(t):
 name,cmd=t
 with open(name+'.txt','w') as f:sp.run(cmd,stdout=f,check=True)
 print(name,flush=True)
with ThreadPoolExecutor(8) as pool:list(pool.map(work,tasks))
