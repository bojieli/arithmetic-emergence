import sys,numpy as np
sys.path.insert(0,'../../round1027/rate')
from fitrate import record,indices
for key in ['wide','zero']:
 data=[]
 for q in ['412','414']:
  a=np.load(q+'iso.npz')
  cl=a['cl'];cal=a['a'][:,cl]
  for s in [1,-1]:
   d=np.load(q+key+str(s)+'.npz')
   b=d['b'];x=d['x'][:,cl]
   V=[]
   for i in range(1027,1048):
    ix=indices(len(b),'dense' if i==1027 else 'random',i)
    y,H,t=record(cal,x,b,ix)
    A=y+.046*H[:,2]
    assert np.diff(A).min()>0
    n=len(ix)//2
    y0,H0,_=record(cal,x[:ix[n]],b,ix[:n])
    assert abs(y0+.046*H0[:,2]-A[:n]).max()<1e-9
    e=1e6*np.column_stack([t,t+.046*H[:,2]])
    late=(ix>=2096)&(ix<=2176)
    V.append(np.r_[(e**2).mean(0)**.5,e[late].mean(0)])
   U=np.array(V);data.append(U)
   print(key,q,s,U[0].round(2),np.abs(U[1:]).mean(0).round(2))
 for sched,X in [('dense',np.array(data)[:,0]),('random',np.array(data)[:,1:].reshape(-1,4))]:
  r=np.mean(X[:,:2]**2,0)**.5;l=abs(X[:,2:]).mean(0)
  print(key,sched,r.round(2),l.round(2),r[1]<r[0]/2,l[1]<l[0]/2)
