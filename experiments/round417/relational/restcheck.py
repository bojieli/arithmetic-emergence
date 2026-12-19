import numpy as np,sys
from radial import profile
def readout(sp,Q,P,g=1.):
    p=profile(sp);x=np.arange(25)//5;z=np.arange(25)%5
    wgt=p['dx'][x]*np.exp(-2j*np.pi*sp*z/5)
    return p['m']*(Q@wgt)+1j*(P@wgt)/g
if __name__=='__main__':
  for sp in (1,2):
    a=np.load(f'rest{sp}.npy');p=profile(sp);t=a[:,0];Q=a[:,1:26];P=a[:,26:]
    u=readout(sp,Q,P);th=-np.unwrap(np.angle(u))
    for s in (slice(None),slice(len(t)//2,None)):
        k=np.polyfit(t[s],th[s],1);print(sp,'omega',k[0],'m',p['m'],'rms residual vs t (rad)',np.std(th[s]-np.polyval(k,t[s])))
    print(' |u| range',abs(u).min(),abs(u).max(),'mean field',Q.mean(1)[[0,100,300,600]])
