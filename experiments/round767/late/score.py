import numpy as np
from pathlib import Path
from init import c
Q=np.array([.8879636367810232,1.4458425181119008])
t=np.arange(721)
def read(tag):
 a=np.loadtxt(f'tour_{tag}_{h}_720_2.txt')
 assert np.isfinite(a).all() and a.shape==(4326,10)
 y=a[a[:,2]==R].reshape(721,2,10)
 assert np.all(y[:,:,0]==t[:,None])
 return y
def score(D):
 pair,m,w=[read(f'{tag}{D}') for tag in ('mw','m','w')]
 single=np.stack([m[:,0],w[:,1]],axis=1)
 probe=np.stack([w[:,0],m[:,1]],axis=1)
 assert np.max(abs(pair[0]-single[0]))<1e-12
 s=slice(start,None)
 x=t[s]-t[s].mean()
 v=(pair[s,:,3]-single[s,:,3])*[1,-1]
 omega=np.polyfit(x,single[s,:,6],1)[0]
 shifts=np.polyfit(x,pair[s,:,6],1)[0]/omega-1
 def fit(i):
  a=2*omega[i]*x
  B=np.stack([x*x/2,x,np.ones_like(x)],axis=1)
  P=np.stack([np.sin(a),np.cos(a)],axis=1)
  def solve(M):return np.linalg.lstsq(M,v[:,i],rcond=None)[0][0]
  return solve(np.column_stack([B,P])),solve(np.column_stack([B,P,x[:,None]*P,x[:,None]**2*P]))
 acc,alt=np.array([fit(i) for i in [0,1]]).T
 pred=c**3*Q/D**2
 ratio=acc[1]/acc[0]
 grad=probe[s,:,9].mean(0)*c*c*[-1,1]
 print(h,start,R,D,'acc pred alt grad micro',1e6*np.stack([acc,pred,alt,grad]),'ratio',ratio,'weighted mismatch',ratio*Q[0]/Q[1]-1,'phase',shifts,'norm',np.min(pair[:,:,5]/pair[0,:,5],axis=0),'drift',v[-1])
 return acc,np.all(abs(acc/pred-1)<.25) and abs(ratio*Q[0]/Q[1]-1)<.2
for h in ['.08','.04']:
 for start in (480,540):
  for R in [36,28,42]:
   try:a,p=score(200);b,q=score(240)
   except FileNotFoundError:continue
   print('distance ratio',a/b,'pass',p and q and np.all(abs(a/b/1.44-1)<.2))
