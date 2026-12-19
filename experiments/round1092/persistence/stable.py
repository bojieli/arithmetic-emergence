import numpy as np,sys,os
from pathlib import Path
out=Path('stable');out.mkdir(exist_ok=True)
def measure(p,f):
 d=np.load(p.name);z=d['z'];W=d['W'];h=z[1]-z[0]
 k=np.arange(-3,4)
 def ind(x):
  q=np.rint(x/h).astype(int)+len(z)//2
  return np.expand_dims(q,-1)+k
 y=h*k;H=np.linalg.pinv(np.c_[y**2,y,np.ones_like(y)])
 x=np.zeros(901);v=0
 steering_slack=5.;bad=0;clip=0
 for i in range(5,900):
  j=ind(x[i]);assert j.min()>=0 and j.max()<len(z)
  steering_slack=min(steering_slack,5.-np.max(abs(z[j]-x[i])))
  powers=np.sum(abs(W[i-5,:,j])**2,axis=1)
  a,b,c=H@np.log(powers)
  if a>=0:bad+=1
  e=np.clip(z[j[3]]-.5*b/a-x[i-5],-4.,4.) if a<0 else 0.
  v=np.clip(v+.007*e,-.75,.75)
  if abs(v+.15*e)>.75:clip+=1
  x[i+1]=x[i]+np.clip(v+.15*e,-.75,.75)
 assert np.max(abs(np.diff(x)))<=.750000001 and steering_slack>0
 t=np.arange(881)
 def phase(delay,back):
  q=x[t] if back else x[t+delay]
  j=ind(q);sel=z[j]
  slack=delay-np.max(abs(sel-x[t+delay,None]))
  if delay==20 or not back:assert slack>0
  u=(q-sel[:,3])/h
  w=0.
  for l in k:
   a=np.prod([(u-m)/(l-m) for m in k if m!=l],axis=0)
   w+=W[t,:,j[:,l+3]]*a[:,None]
  amp=np.linalg.norm(w,axis=1)
  corr=np.sum(w[1:]*w[:-1].conj(),axis=1)/(amp[1:]*amp[:-1])
  return np.stack([q,amp,np.r_[0,np.angle(corr).cumsum()],np.r_[1,np.abs(corr)]]),slack
 data,slack=phase(20,True)
 fast,s1=phase(5,False)
 s5=phase(5,True)[1]
 np.savez_compressed(str(f)+'.tmp',track=data,fast=fast,s5=s5,s20=slack,s1=s1,steering=steering_slack,bad=bad,clip=clip)
 os.replace(str(f)+'.tmp.npz',f)
for p in sorted(Path('compact').glob('*_900_*.npz')):
 if not (out/p.name).exists():measure(p,out/p.name)
