from solve import *
from scipy.special import roots_legendre
def real(d,W,k,T,dt):
 m=mass(k)
 a,w=roots_legendre(300)
 u=(a+1)*4.75;w=w*4.75*np.exp(-u*u/2)
 q=u[:,None]*c/12;wq=w[:,None]*np.sqrt(2/np.pi)
 if d:
  p=u[None,:]*c/W
  wp=w[None,:]*(np.sqrt(2/np.pi) if d==1 else u[None,:])
 else:p=0;wp=1
 o=np.sqrt(q*q+p*p+m*m)
 beta=p*p/(m*m+p*p)
 # temporal cos and sin fundamental solutions, with both signs of longitudinal momentum
 tau=T-dt*beta
 shift=dt*beta
 return np.sum(wp*wq*np.cos(q*shift)*(np.cos(o*tau)-1j*m/o*np.sin(o*tau)))
rows=[]
for d,W in cases():
 h=np.load(f'data/{d}_{W}.npz')
 for r in [.8,1.25]:
  pathdata=np.load(f'../../round1221/memory/data/0.125_0.0625_{r}_0.npz')['q']
  x=pathdata[:,6];delay=path(r,0)
  for k in (1,2):
   obs=h[f'{r}_0'][k-1]
   E=[]
   for idx in (0,384,521,624,800,960,1024):
    dt=delay[idx]
    ref=real(d,W,k,t[idx]+dt,dt)
    E.append(abs(ref-obs[idx]))
   rest=h['rest'][k-1]
   E.append(abs(real(d,W,k,352,0)-rest[-1]))
   dt=delay[960];m=mass(k)
   # paraxial, retaining free spreading over the elapsed time and shift
   A=d/2/m*(np.arctan((240-dt)*c*c/(m*W**2))-np.arctan((240+dt)*c*c/(m*W**2)))
   rows.append(dict(d=d+1,W=W,r=r,k=k,realerr=max(E),patherr=max(abs(x-c*delay)),shapeerr=max(abs(obs[800:]-h[f'{r}_1'][k-1,800:])) if W==12 else '',paraxial=A))
save('verify',rows)
