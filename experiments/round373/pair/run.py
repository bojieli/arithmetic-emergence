import numpy as np,json
from pathlib import Path
out={}
for p in sorted(Path('.').glob('t*_-1.json')):
 n=p.stem[:-3];D=int(n.split('_')[1])
 b,a,c=[np.loadtxt(n+'_'+str(j)+'.dat') for j in [0,1,-1]]
 assert b.shape==a.shape==c.shape==(D+129,65)
 t=a[:,0];m=t>=D+48
 for i in [5,7,1,3]:
  ref=(b[:,i+1]-b[:,i+9])/(b[:,i]+b[:,i+8])
  curves=np.array([z[:,i+1]/z[:,i]-ref for z in [a,c]])
  mean=curves.mean(axis=0)
  acc=np.array([2*np.polyfit(t[m]-D,v[m],2)[0] for v in curves])
  retained=min(z[-1,i]/z[0,31]*2 for z in [a,c])
  print(n,i,*['%.8g'%v for v in [acc.mean(),*acc,mean[-1],abs(mean[t<=D-64]).max(),retained,-acc.mean()*D*D]])
  if n.startswith('tmain'):out[i,D]=acc.mean()
for i in [5,7,1,3]:
 if (i,192) in out and (i,128) in out and (i,160) in out:
  ds=np.array([128,160,192])
  y=np.array([-out[i,d] for d in ds])
  if y.min()>0:print('exponent',i,-np.polyfit(np.log(ds),np.log(y),1)[0])
