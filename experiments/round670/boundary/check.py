from pathlib import Path
import sys
sys.path.insert(0,'../../round466/native')
from balance import coeff,kernel
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
np.set_printoptions(precision=10)
def check(w,N=4,cut=None,n=1):
 d=np.load(f'../../round466/native/fine_{w}_{N}.npz')
 r0=d['r'];X=d['X']
 h=.25/n;r=(np.arange(len(r0)*n)+.5)*h
 sp=CubicSpline(np.r_[-r0[1::-1],r0],np.concatenate([X[1::-1],X]))
 Z=sp(r)
 if cut:
    Z[:,:,2:]*=np.cos(.5*np.pi*np.clip((r-cut)/80,0,1))[:,None,None]**2
    sp=CubicSpline(np.r_[-r[1::-1],r],np.concatenate([Z[1::-1],Z]))
 dr=sp(r,1)
 v=4*np.pi*r*r*h
 radial=Z[:,:,0].mean(axis=1)
 R=r0[-1];tail=(1-X[-1,:,0].mean())*R
 U=coeff(N)
 a=Z@U.T
 lower=np.min(a[:,:,0].real-2*np.sum(abs(a[:,:,1:N+1]),axis=-1))
 upper=np.max(a[:,:,0].real+2*np.sum(abs(a[:,:,1:N+1]),axis=-1))
 # evaluate time averages by exact quadrature with >4N phase samples
 t=2*np.pi*np.arange(6*N+1)/(6*N+1)
 K=np.arange(-N,N+1)
 A=a[:,:,K]@np.exp(1j*K[:,None]*t)
 A=A.real
 ex=np.roll(A,1,axis=1)
 ey=(a[:,:,K]@np.exp(1j*K[:,None]*t)*0).real
 for j in range(5):ey[:,j]=(a[:,j,K]@np.exp(1j*K[:,None]*(t+4*np.pi*j/5))).real
 F=np.zeros_like(A);V=np.zeros_like(A)
 for b in (ex,ey):
    F+=(A-b)**2*(A+b)/16
    V+=((A-b)*(A+b))**2/64
 f=F.mean(axis=(1,2));V=V.mean(axis=(1,2))
 p=K*w
 T=.5*np.mean(np.sum(abs(a[:,:,K]*p)**2,axis=-1),axis=1)
 G=.5*np.mean(np.sum(dr**2,axis=-1),axis=1)
 q=v@f
 T,G,V=v@T,v@G+2*np.pi*tail**2/(r[-1]+h/2),v@V
 e=T+G+V
 Q=4*np.pi*tail
 c0=np.min(np.diff(radial))
 flux=np.cumsum(f*v)
 end=r[:-1]+h/2
 mismatch=np.max(abs(flux[:-1]-4*np.pi*end**2*np.diff(radial)/h))/Q
 center=1-h*(r@f)
 rms=np.sqrt((v*r*r)@f/q)
 # exact torus Fourier coefficient <F5> and free shell
 _,FF=kernel(Z,N)
 shells=[]
 for k in range(5,3*N+1,5):
    z=FF[k].mean(axis=1)
    # exact quadrature via orthogonality of real fields
    zz=F.mean(axis=1)@np.exp(-1j*k*t)/len(t)
    assert np.max(abs(z-zz))<2e-15
    intg=v*z*np.sinc(k*w*r/np.pi)
    shells.extend([abs(intg.sum()),abs(intg).sum(),abs(v@z)])
 return np.array([lower,upper,Q,q,e,T,G,V,(q-e)/q,(q-2*V-4*G/3)/q,(3*T-G-3*V)/q,center,sp(0)[:,0].mean(),c0,mismatch,rms,*shells])
if __name__=='__main__':
 print('w N cut refinement min max Qtail q E T G V relQ-E deficit virial centerPredict center minDiff maxFluxErr rms [shell L1 temporal]*')
 for w in [.394591845,.407,.4089,.412,.414]:
    for N in [1,2,3,4]:
        print(w,N,0,1,*check(w,N))
    for cut in [None,200]:
        for n in (2,4):
            print(w,4,cut or 0,n,*check(w,4,cut,n))
