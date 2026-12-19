import numpy as np
import json
from pathlib import Path
from math import pi
K=.20890894205034952;C=12*(1+K)
F=[.2*np.log(x)-.8 for x in [84.79318771573914,35.209983648649875,35.209983648649875,84.79318771573914]]
v0=2/(2+.04*F[0]);E=[v0,2-v0,2-v0,v0];kin=sum(1/(E[i]*E[i-1]) for i in range(4))/4
def trial(c):
    assert c['n']==1 and not c['paired']
    X,W=c['M'],c['W'];s=c['source'];q=c['q'];gamma=c['coupling'];dt=.2
    bare={1:K,5:1.};law=bare if c['law']=='full' else {1:.8*K,4:.2*K}
    z=c['modes'][1];r=z['r'];x=np.arange(X);w=np.arange(W)
    a=np.minimum(x,X-x)*dt/c['sx']
    y=(np.mod(w+W/2,W)-W/2)*dt
    u=s*np.array(z['cell'])[x%5]*np.exp(-.5*a*a)*np.cos(.5*np.pi*np.clip(a-2,0,1))**2
    u=u[None,:]*np.exp(-.5*(y[:,None]/c['width'])**2+1j*q*y[:,None])
    p=u*complex(*z['prev']);m=np.zeros((W,X));b=m.copy()
    shift={d:2-2*np.cos(2*np.pi*r*d*(x%5)/5) for d in [1,4,5]}
    def lap(g,charged=False):
        v=np.zeros_like(g)
        for j,k in bare.items():
            v+=k*((4+(shift[j] if charged else 0))*g-np.roll(g,j,1)-np.roll(g,-j,1)-np.roll(g,j,0)-np.roll(g,-j,0))
        return v
    def filt(g):return g-lap(g)/C
    def terms(x,m,grad=True):
        h=filt(m);f=h/np.hypot(1.,h)
        M=np.zeros_like(m);D=np.zeros_like(x);B=np.zeros_like(m)
        for j,k in law.items():
            M+=.5*k*shift[j]*abs(x)**2
            if grad:D+=2*k*shift[j]*f*x
            for axis in (0,1):
                for sign in (-1,1):
                    g=x-np.roll(x,sign*j,axis);m0=h-np.roll(h,sign*j,axis)
                    M+=.5*k*(m0**2+.5*abs(g)**2)
                    if grad:
                        factor=k*(f+np.roll(f,sign*j,axis));D+=factor*g;B+=factor*m0
        U=np.sum(-gamma*f*M+h**6/6)*dt**2
        if grad:return U,gamma*D,filt(gamma*(M/(1+h*h)**1.5+B)-h**5)
        return U
    # Gauge away the cell boundary twist by phased Fourier cell amplitudes.
    wx=2*pi*np.fft.fftfreq(X//5)/5;ww=2*pi*np.fft.fftfreq(W)
    A=np.zeros((X//5,5,5),dtype=complex)
    for i in range(5):
        A[:,i,i]=K*(2+shift[1][i])+4*np.sin(2.5*wx)**2
        A[:,i,(i+1)%5]=-K*np.exp(1j*wx)
        A[:,i,(i-1)%5]=-K*np.exp(-1j*wx)
    lam,P=np.linalg.eigh(A)
    def wave(t):return 4*K*np.sin(t/2)**2+4*np.sin(2.5*t)**2
    def angular(y):
        z=np.fft.fft2(y.reshape(W,X//5,5),axes=(0,1),norm='ortho')
        return np.einsum('xij,wxi->wxj',P.conjugate(),z*np.exp(-1j*wx[:,None]*np.arange(5)[None,:]))
    def branch(q,p,l):
        aa,bb,cc,dd=1.,0.,0.,1.
        for f in F:
            t=2+.04*(f-l)
            aa,bb,cc,dd=t*aa-cc,t*bb-dd,aa,bb
        theta=np.arccos(.5*(aa+dd))
        z=(np.exp(-1j*theta)-aa)/bb
        plus=(p-z.conj()*q)/(z-z.conj())
        return np.sum(theta*z.imag*(abs(plus)**2+abs(q-plus)**2))*.25
    def measured(t):
        Q=.5*branch(angular(u),angular(p),lam[None,:,:]+wave(ww)[:,None,None])
        H=wave(2*pi*np.fft.fftfreq(X))[None,:]+wave(ww)[:,None]
        R=branch(np.fft.fft2(m,norm='ortho').ravel()[1:],np.fft.fft2(b,norm='ortho').ravel()[1:],H.ravel()[1:])
        Z=.5*kin*(v0*np.mean(m-b))**2*X*W
        U=terms(u,m,False)
        V=sum(terms((u+p)*e/(2*v0),(m+b)*e/(2*v0),False) for e in E)/4
        return dict(tick=t,second=Q,uniform=Z,nonuniform=R,raw=U,interaction=V)
    rows=[measured(0)]
    for i in range(8):
        _,g,j=terms(u,m)
        u,p=2*u-p+.04*(F[i%4]*u-lap(u,True)+g),u
        m,b=2*m-b+.04*(F[i%4]*m-lap(m)+j),m
        if i%4==3:rows.append(measured(i+1))
    return dict(index=c['index'],law=c['law'],rows=rows)
if __name__=='__main__':
    cases=json.loads(Path('schedule.json').read_text())
    print(json.dumps([trial(cases[i]) for i in (2,3)],indent=2,allow_nan=False))
