import subprocess as sp,numpy as np
from concurrent.futures import ThreadPoolExecutor
w=.4089
x=np.fromfile(f'i{w}.bin');q,p=x[2:].reshape(2,1402,25)
r=np.arange(1400,4002)
Q=np.r_[q[:1400],q[1399:1400]*1399/r[:,None]]
P=np.r_[p[:1400],np.zeros((len(r),25))]
np.r_[w,0,Q.ravel(),P.ravel()].tofile('thick.bin')
def run(t):
 edge,L,c=t
 with open(f't{w}_{edge}_{L}.txt','w') as f:sp.run(['./thick','1','.05','0','thick.bin',str(edge),'100000',str(L),str(c)],stdout=f,check=True)
 print(t,flush=True)
with ThreadPoolExecutor(4) as p:list(p.map(run,[(800,1400,.01),(1200,1400,.01),(800,2800,.005),(1200,2800,.005)]))
