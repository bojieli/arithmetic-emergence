from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np,subprocess
def run(job):
    tag,eta,mode,eps,seed,h,dt,edge,L,c,T=job
    n=round((edge+L)/h)
    r=np.arange(n+1)*h
    f=Path('data')/tag
    if eta>=0:
        u=np.array([1.9021130325903068]+[.5877852522924738]*4)
        m=.41562693777745;w={'narrow':80.,'wide':120.}.get(tag,100.)
        E=18.242752486263
        A=np.exp(-.5*(r/w)**2)[:,None,None]*u[None,:,None]*np.exp(4j*np.pi*np.arange(5)/5)*np.sqrt(2*E/(m*m*np.pi**1.5*w**3))
        x=A.real;v=eta*m*A.imag
        def energy(d):
            q=x*d
            z=q*(2+q)
            def neighbor(k):return np.array([np.roll(z[:,i],k*i,axis=1) for i in range(5)]).transpose(1,0,2)
            a=4*z-np.roll(z,-1,axis=1)-np.roll(z,1,axis=1)-neighbor(1)-neighbor(-1)
            V=(a*z).mean((1,2))/64
            D=-r[:,None,None]/w**2*q
            y=4*np.pi*r*r*(V+.5*((d*v)**2+D**2).mean((1,2)))
            return h/3*(4*y[1:-1:2].sum()+2*y[2:-1:2].sum())
        from scipy.optimize import brentq
        a=brentq(lambda d:energy(d)-E,.1,2.)
        data=np.stack([x,v])*a
    else:
        a=np.fromfile('../r481/native_1_0.05_600_12000.bin')[2:].reshape(2,-1,5,5)
        data=a[:,:n+1]
    data.astype('d').tofile(str(f)+'.bin')
    with open(str(f)+'.txt','w') as out:
        subprocess.run(['./clock',str(f)+'.bin',mode,'orig',*map(str,[eps,dt,h,T,edge,seed,L,c])],stdout=out,check=True)
    print(job,flush=True)
def config(tag,eta,mode='y',eps=1e-6,seed=4,h=2,dt=.2,edge=600,L=600,c=.08,T=50000):
    return tag,eta,mode,eps,seed,h,dt,edge,L,c,T

jobs=[config('fine',0,h=1,dt=.1),config('far',0,edge=1200,L=1400,c=.01),config('half',0,dt=.1),config('stand',0),config('ell01',.1),config('ell05',.5),config('rot',1),config('narrow',0),config('wide',0),config('seed0',0,seed=0),config('rot0',1,seed=0)]
Path('data').mkdir(exist_ok=True)
def solve(j):
    run(j)
    f='data/'+j[0]
    np.savez_compressed(f,y=np.loadtxt(f+'.txt',skiprows=1))
with ThreadPoolExecutor(6) as p:list(p.map(solve,jobs))
