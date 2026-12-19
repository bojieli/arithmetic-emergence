from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import i0
from scipy.integrate import cumulative_trapezoid as integ
from numpy.polynomial.legendre import leggauss
W=70.
A=.009208151015845567
m=np.sqrt((1-np.cos(2*np.pi/5))/4)
def initial(v,s,h=.1,N=40):
    ell=np.arange(0,650+h,h)
    b=10.
    g=-.5*m*m*A*A*ell*np.exp(-(ell**2+b**2)/W**2)
    avg=np.zeros_like(s)
    for mu,w in zip(*leggauss(N)):
        a=g*i0(2*ell*b*np.sqrt(1-mu**2)/W**2)
        F=CubicSpline(ell,integ(a,ell,initial=0))
        avg+=w*.5*(F(s/(1-v*mu))-F(s))
    return avg
def analysis(n):
    mpath=Path(f'../../round1107/strain/compact/ax{n}.npz')
    rpath=Path('../../round1103/moving/compact/'+{2:'symr',3:'tr'}[n]+'.npz')
    d,u=np.load(mpath),np.load(rpath)
    t=np.arange(401)
    v=d['params'][3]
    s=t*np.sqrt(1-v*v)
    resample=lambda a:CubicSpline(np.arange(len(a)),a)(s)
    def features(x):
        q=x[:,0]+1j*x[:,1]
        return x[:,4], -np.unwrap(np.angle(q))/m,abs(q)
    scalar,phi,amp=[a[t]-resample(b) for a,b in zip(features(d['nominal']),features(u['nominal']))]
    pred=initial(v,s)
    fine=initial(v,s,h=.025,N=80)
    rms=lambda a:np.sqrt(np.mean(a*a))
    print(n,'scalar rms measured/pred/error, ratio, quadrature change',rms(scalar),rms(pred),rms(scalar-pred),rms(scalar-pred)/rms(scalar),np.max(abs(pred-fine)))
    for k,z in [('actual',scalar),('prediction',pred),('phase/m',phi),('int(prediction)',integ(pred,s,initial=0)),('int(actual)',integ(scalar,s,initial=0)),('amplitude',amp)]:
        print(n,k,'min @t, max @t, end',z.min(),z.argmin(),z.max(),z.argmax(),z[-1])
    np.savetxt(f'early{n}.csv',np.c_[t,s,scalar,pred,phi,integ(pred,s,initial=0),amp],delimiter=',',header='time,age,mean_diff,retarded,phase_diff_over_m,int_retarded,amp_diff',fmt='%.12g')
if __name__=='__main__':
    for n in [2,3]:analysis(n)
