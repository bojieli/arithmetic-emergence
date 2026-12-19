import numpy as np,subprocess
from concurrent.futures import ThreadPoolExecutor
def job(j):
 dt,e,T=j
 x=np.frombuffer(subprocess.check_output(['./secondary','1',str(dt),'1','200',str(T),str(e)]),float).reshape(-1,3)
 np.savez_compressed(f'sec_{dt}_{e}.npz',z=x[:,0]+1j*x[:,1],E=x[:,2])
with ThreadPoolExecutor(2) as p:list(p.map(job,[(.1,.001,2000000),(.1,0,2000000),(.05,.001,1250000)]))
