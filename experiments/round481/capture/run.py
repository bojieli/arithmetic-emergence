from concurrent.futures import ThreadPoolExecutor
import numpy as np,subprocess as sp,sys
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from balance import coeff
from launch import init
from pathlib import Path
w=.394591845;m=.41562693777745
def run(job):
    name,h,dt,edge,L,c,T=job
    key=f'{name}_{h}_{dt}_{edge}_{T}'
    n=round(4000/h)+2
    r=np.arange(n)*h
    d=np.load(f'fine_{w}_4.npz')
    Y=d['X'].copy();Y[:,:,0]-=1
    U=coeff(4);rr=d['r']
    S=CubicSpline(np.r_[-rr[0],rr],np.concatenate([Y[:1],Y]))
    def native(scale=1,double=1):
        R=r/scale
        A=S(R.clip(max=rr[-1]));A[:,:,0]*=np.minimum(1,rr[-1]/np.maximum(1,R[:,None]))
        X=A@U.T
        q=X[:,:,0,None].real.copy()*np.ones(5)
        p=q*0
        for j in range(1,5):
            v=X[:,:,j,None]*np.exp(1j*j*4*np.pi*np.arange(5)/5)
            if j>=2:v*=np.cos(.5*np.pi*np.clip((R-200)/80,0,1))[:,None,None]**2
            if j==2:v*=double
            q+=2*v.real;p+=2*j*w*v.imag
        return q,p
    def energy(q,p):
        end=round((edge+L)/h)
        z=q*(2+q)
        def neighbor(k):return np.array([np.roll(z[:,i],k*i,axis=1) for i in range(5)]).transpose(1,0,2)
        a=4*z-np.roll(z,-1,axis=1)-np.roll(z,1,axis=1)-neighbor(1)-neighbor(-1)
        V=(a*z).mean((1,2))/64
        u=q*r[:,None,None]
        v=np.gradient(u,h,axis=0)
        v[2:-2]=(u[:-4]-u[4:]+8*(u[3:-1]-u[1:-3]))/(12*h)
        v[1]=(-u[1]-u[3]+8*u[2])/(12*h)
        y=4*np.pi*(r**2*V+.5*((r[:,None,None]*p)**2+(v-q)**2).mean((1,2)))
        return h/3*(4*y[1:end:2].sum()+2*y[2:end:2].sum())
    q,p=native()
    E=energy(q,p)
    if name in ('narrow','wide'):q,p=native(.9 if name=='narrow' else 1.1)
    if name in ('zero2','neg2'):q,p=native(double=0 if name=='zero2' else -1)
    if name=='rev':
        init(np.load(f'fine_{w}_1.npz'),h,200,key+'.raw')
        q,p=np.fromfile(key+'.raw')[2:].reshape(2,-1,5,5)
        q=np.pad(q,((0,n-len(q)),(0,0),(0,0)));p=np.pad(p,((0,n-len(p)),(0,0),(0,0)))
        b=round(1000/h)
        q[b+1:]=q[b]*1000/r[b+1:,None,None]
    if name[0] in 'gio' and name!='orig':
        W=float(name[1:]);chirp={'i':-2,'o':2,'g':0}[name[0]]
        psi=np.exp(-.5*(r/W)**2*(1-1j*chirp))
        u=np.array([1.9021130325903068]+[.5877852522924738]*4)
        A=psi[:,None,None]*u[None,:,None]*np.exp(4j*np.pi*np.arange(5)/5)*np.sqrt(2*E/(m*m*np.pi**1.5*W**3))
        q=A.real;p=m*A.imag
    a=brentq(lambda a:energy(a*q,a*p)-E,.1,2)
    np.r_[w,0,(q*a).ravel(),(p*a).ravel()].tofile(key+'.bin')
    with open(key+'.txt','w') as f:sp.run(['./capture',str(h),str(dt),'0',key+'.bin',str(edge),str(T),str(L),str(c),key+'.dat'],stdout=f,check=True)
    y=np.loadtxt(key+'.txt',skiprows=1)
    u=np.fromfile(key+'.dat').reshape(len(y),13,5,5)
    amp=np.fft.fft(u,axis=-1)/5
    np.savez_compressed(key+'.npz',y=y,a=a,A=amp[:,::1,:,[2,4]].astype('complex64'))
    print(key,a,y[0,4],y[-2000:,1].mean(),y[-1,6],flush=True)
names=['native','wide','narrow','zero2','neg2','rev','g12','g25','g50','g100','i50','o50']
if __name__=='__main__':
    with ThreadPoolExecutor(6) as pool:list(pool.map(run,[(n,1,.05,600,600,.08,12000) for n in names]))
