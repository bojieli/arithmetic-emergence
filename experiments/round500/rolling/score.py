import numpy as np,glob,os
from scipy.interpolate import CubicSpline
def read(f):
 X=np.load(f).reshape(-1,25,5,25)
 W=X[:,:,:,12]@np.exp(4j*np.pi*np.arange(5)/5)/5
 p=np.r_[0,np.angle((W[1:]*W[:-1].conj()).sum(1)).cumsum()]
 return np.column_stack((p,np.unwrap(np.angle(W[:,0]/W[0,0]))))
for f in sorted(glob.glob('rolling/*_tan_0_*.npy')):
 fam,_,_,dx,dt=os.path.basename(f)[:-4].split('_')
 ref=read(f);tt=np.arange(len(ref))*.5
 interp=CubicSpline(tt,ref)
 for mode in ('bare','tan','shift'):
  for H in (.001,.0005):
   p=[f.replace('tan_0',mode+'_'+str(sign*H).replace('0.','.')) for sign in (1,-1)]
   if not all(map(os.path.isfile,p)):continue
   data=np.stack([read(q) for q in p]);t=np.arange(data.shape[1])*.5
   s=t+np.array([[1],[-1]])*H*t**2/2
   err=data-interp(s)
   for lo,hi in ((10,50),(50,90)):
    if t[-1]<hi:continue
    a=(t>=lo)&(t<=hi)
    def slope(x):return np.polyfit(t[a],x[a],1)[0]
    rest=slope(interp(t))
    e=np.stack([slope(y)/rest for y in err])
    v=(e[0]-e[1])*.5
    print(fam,mode,H,dx,dt,lo,hi,'oddPPM',np.round(v*1e6,3),'evenPPM',np.round(e.mean(0)*1e6,3),'endRad',np.round(err[:,a,0][:,-1],6),'fraction',round(v[0]/(H*(hi+lo)/2),6))
