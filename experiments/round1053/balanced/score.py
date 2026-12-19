import numpy as np
t=np.arange(3585)
results=[]
for w in [720,1440,2880]:
 a=[]
 for q in ['l','m','p','414']:
  p,n=[np.load(f'{q}_{w}_{s}.npz') for s in [1,-1]]
  assert abs(np.trapezoid(p['b']))<1e-11
  assert abs(np.trapezoid(abs(p['b']))-.7122375)<1e-10
  a.append([p['e'],n['e']])
 z=np.array(a)*1e6
 x=z[:,:,abs(t-1820)<=w//2]
 l=z[:,:,1820+w//2+209:1820+w//2+290]
 rms=(np.mean(x*x,(1,2)))**.5
 late=abs(l.mean(2)).mean(1)
 print(w,'rms, late',np.c_[rms,late].round(3),'span',np.mean(np.ptp(x,axis=0)**2,(0,1))**.5)
 results.append(np.r_[rms[:,1],late[:,1].mean()])
r=np.array(results)
print('ratio, pass',r[-1]/r[0],np.all(np.diff(r,axis=0)<0,axis=0)&(r[-1]<r[0]/2))
