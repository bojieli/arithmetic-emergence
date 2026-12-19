import subprocess as sp
from concurrent.futures import ThreadPoolExecutor
def execute(t):
 b,edge,dt=t
 cmd=['./extended','.5',str(dt),'0',f'init{b}_0.5_0.bin',str(edge),'100000']
 name=f'late_{b}_{edge}_{dt}.txt'
 with open(name,'w') as f:sp.run(cmd,stdout=f,check=True)
 print(name,flush=True)
with ThreadPoolExecutor(8) as pool:list(pool.map(execute,[(b,edge,dt) for dt in [.05,.025] for b in [1.0,1.2] for edge in [400,800]]))
