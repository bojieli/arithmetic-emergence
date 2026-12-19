from compact import *
def synthetic(key,dt):
 tgt=targets[key];w=tgt[0];t=np.arange(0,200000,10)
 x=np.zeros((len(t),148),complex);x[:,3]=np.exp(-1j*w*t)
 for j in [0,1]:
  om=tgt[j+1];f=2*w-om
  x[:,1+j]=np.exp(-1j*f*t)
  x[:,4+96*j:52+96*j]=x[:,1+j,None]
  for R in [52,76]:
   for z in [0,1]:
    k=-om-z*w;q=-np.sqrt(k*k-(.41562694*z)**2)
    v=np.exp(1j*(q*np.arange(4)[None,:]-k*t[:,None]))*np.sqrt(-2*tgt[3+3*j+z]*240*f/q)
    x[:,R+4*z:R+4*z+4]+=v if z else 2*v.real
 wc,y=measure(x,tgt,dt)
 z=score(wc,y[0],dt,52)
 print(key,z[-1],tgt[-1],z[-1]/tgt[-1]-1)
 assert abs(z[-1]/tgt[-1]-1)<.001
for k in 'abcd':synthetic(k,.025)
