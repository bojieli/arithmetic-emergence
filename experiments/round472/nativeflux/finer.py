import subprocess as sp,numpy as np
from concurrent.futures import ThreadPoolExecutor
tasks=[]
for w in [.394591845,.4089,.412]:
 d=np.load(f'native_{w}_4.npz')
 for h in [.5,1.]:
  cut=round(1000/h);step=round(h/.25)
  q,p=(d['X'][::step]-1).reshape(-1,25),d['P'][::step].reshape(-1,25)
  q,p=q[:cut],p[:cut]
  r=np.arange(cut,round(1400/h)+2)
  Q=np.r_[q,q[-1:]*(cut-1)/r[:,None]]
  P=np.r_[p,np.zeros((len(r),25))]
  np.r_[w,0,Q.ravel(),P.ravel()].tofile(f'j{w}_{h}.bin')
  if h==1.:
   a=np.fromfile(f'i{w}.bin');b=np.fromfile(f'j{w}_{h}.bin'); print('input diff',max(abs(a-b)))
  for dt in ([.025,.0125] if h==.5 and w==.394591845 else [.0125] if h==1. else [.025]):
   tasks.append((f'f{w}_{h}_{dt}',['./run',str(h),str(dt),'0',f'j{w}_{h}.bin','800','40000']))
def go(t):
 name,cmd=t
 with open(name+'.txt','w') as f:sp.run(cmd,stdout=f,check=True)
 print(name,flush=True)
with ThreadPoolExecutor(4) as p:list(p.map(go,tasks))
