import numpy as np,itertools
def test(n,F):
 U=np.roll(np.eye(n),1,axis=1);x=np.arange(n)
 low=np.full(len(F),np.inf);r=n//2
 for k in range(r,0,-1):
  for j in range(n):
   v=-2*np.cos(2*np.pi*(j+k*F)/n)
   H=np.broadcast_to(4*np.eye(n)-U-U.T,(len(F),n,n)).copy()
   H[:,x,x]+=v
   low=np.minimum(low,np.linalg.eigvalsh(H)[:,0]*(r/k)**2/8)
 return np.sqrt(np.maximum(0,low))
for n in [3,5,7,9,11,13,15,17,19,21,23,25,27,29,31]:
 F=np.arange(1,n)[:,None]*np.arange(n)%n
 g=test(n,F)
 print('linear',n,g[0],g.max(),(1+np.where(g>g.max()-1.e-9)[0]).tolist(),flush=True)
 if n>7:continue
 best=0;winners=[]
 for i in range(0,n**(n-1),2048):
  z=np.arange(i,min(i+2048,n**(n-1)))
  f=np.c_[np.zeros(len(z),int),(z[:,None]//n**np.arange(n-1))%n]
  t=test(n,f)
  if t.max()>best+1e-9:best=t.max();winners=[]
  winners.extend(f[t>best-1e-9].tolist())
 print('global',n,best,len(winners),winners[:10],flush=True)
