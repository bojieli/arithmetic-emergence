from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_trapezoid
from init import c,profile
def first(h,dr,R):
 Q,U=profile()
 U-=U.mean((1,2),keepdims=True)
 r=np.arange(0,49,dr)[:,None]
 z=np.arange(-int(48/h),int(48/h)+1)*h
 rad=np.hypot(r,z)
 k=rad/(c*.02);j=k.astype(int)
 wave=np.exp(4j*np.pi*np.arange(5)/5)/5
 V=np.einsum('amjn,j->amn',U,wave)
 p=np.sum(abs(V[:,:,j]*(1-(k-j))+V[:,:,j+1]*(k-j))**2,axis=1)/25
 w=np.clip((R-rad)/4,0,1)
 weight=2*np.pi*dr*h*w*w*(3-2*w)*r
 return np.array([np.sum(weight*f) for f in (p[0],p[0]+p[1]/.407**2)])
def fit(y,phi,lo,d):
 t=np.arange(len(y));u=(t-t[lo:].mean())/100
 b=np.array([np.ones_like(u),u,u*u/2]).T
 X=np.column_stack([b,b*np.cos(2*phi[:,None]),b*np.sin(2*phi[:,None])])
 def acc(f,M=X):return np.linalg.lstsq(M[lo:],f[lo:],rcond=None)[0][2]/10000
 integ=lambda f:cumulative_trapezoid(f,initial=0)
 return np.array([acc(y)*1e6,acc(y,b)*1e6,acc(y)/acc(integ(integ(2*c**3*.8879636367810232/(d-y)**2)))])
def test(root,dr):
 for f in sorted(root.glob('*_pair*_.04_*_'+str(dr)+'.txt')):
  law,job,h,T,_=f.stem.split('_');T=int(T);D=int(job[4:])
  a=np.loadtxt(f).reshape(T+1,2,3,10)
  assert np.isfinite(a).all() and np.all(a[:,:,:,0]==np.arange(T+1)[:,None,None])
  if T==2:
   for i,R in enumerate([32,40,44]):
    e=first(float(h),dr,R)
    assert np.max(abs(a[0,:,i,:][:,[4,7]]-e))<1e-10
   print(f,'initial moments verified')
   continue
  assert T==760
  t=np.arange(T+1)
  phi=.407*t
  if law!='uniform':
   n=dict(xy=771,tour=769,rotor=770)[law]
   x=np.loadtxt(f'../../round{n}/distances/tour_{job}_.04_760_2.txt').reshape(T+1,2,3,8)[:,:,1,:]
   if dr==2:phi=x[:,:,6].mean(1)
  for lo in [560,600]:
   ref=fit(x[:,0,3]-x[:,1,3],phi,lo,D)[0] if dr==2 else np.nan
   for i,R in enumerate([32,40,44]):
    z=a[:,:,i]
    b=np.array([fit(z[:,0,j]-z[:,1,j],phi,lo,D) for j in [3,6]])
    print(dr,law,D,lo,R,'a bare K',b.ravel(),'axis',ref,'retained',z[-1,:,4].mean()/z[0,:,4].mean(),'width',z[-1,:,5].mean()/z[0,:,5].mean(),'discrepancy',b[0,0]/ref-1,b[1,0]/b[0,0]-1)
if __name__=='__main__':
 test(Path('.'),2)
 test(Path('../../round790/volume'),1)
