import os
import numpy as np, csv, sys
from pathlib import Path
j=np.array([1,4,6,9,11,14,16])
b=np.array([73920,13860,-9240,-2464,2016,264,-231])/625000.
ix=np.arange(5)
U=np.roll(np.eye(5),1,axis=1)
mx=(2*np.eye(5)-U-U.T)/8
directions={'y':(1,0),'w':(0,1),'diag':(1,1),'tilt':(3,4)}
def sym(x):
    return (2*(1-np.cos(x[...,None]*j))*b).sum(-1)
def grad(x,h):
    return 4*np.sin(2.5*x)**2*(1+np.sin(2.5*x)**2/3)/(25*h*h)
def band(q,h,r,d):
    a,c=directions[d]
    my=sym(a*q[:,None]+r*ix*(2*np.pi/5))
    ev,V=np.linalg.eigh(mx+my[:,:,None]*np.eye(5))
    ev+= (grad(a*q,h)+grad(c*q,h)+sym(c*q))[:,None]
    phi=V[0,:,0]; phi*=np.sign(phi.sum())
    power=(phi@V)**2
    assert ev.min()>-1e-10
    om=np.sqrt(np.maximum(ev,0))
    if r==0 and q[0]==0:om[0,0]=0.
    return om,power,phi
def source(N,ds):
    x=np.minimum(np.arange(N),N-np.arange(N))*ds
    psi=np.where(x<=5,np.cos(np.pi*x/10)**4,0)
    return np.fft.rfft(psi/psi.sum()).real
def trace(h,r,d,L=480,dt=.05):
    ds=h/np.hypot(*directions[d])
    N=10*int(np.ceil(L/ds/10))
    q=2*np.pi*np.arange(1+N//2)/N
    om,power,phi=band(q,h,r,d)
    scale=np.full_like(q,2/(N*ds)); scale[[0,-1]]*=.5
    wn=source(N,ds)
    ids=np.rint(np.array([40,80,120])/ds/5)*5
    B=scale[:,None]*np.cos(q[:,None]*ids)
    B=np.column_stack((B,B*wn[:,None]))
    # Omit projections only below roundoff. Fixed-point symmetry gives even transfer.
    use=power>1e-20
    freq=om[use]
    amp=power[use,None]*B[np.where(use)[0]]
    t=np.arange(round(180/dt)+1)*dt
    out=np.empty((len(t),6))
    # sin(ωt)/ω from exact continuous evolution sampled on t; recurrence with periodic restarts.
    w=2*np.cos(freq*dt)
    for start in range(0,len(t),200):
        s=t[start]
        prev=(s-dt)*np.sinc(freq*(s-dt)/np.pi)
        cur=s*np.sinc(freq*s/np.pi)
        for k in range(start,min(len(t),start+200)):
            out[k]=cur@amp
            prev,cur=cur,w*cur-prev
    return t,ids*ds,out
def run(h,r,d,L=480,dt=.05):
    f=Path('traces')/f'{d}_{h}_{r}_{L}_{dt}.npz'
    if f.exists() and not os.getenv("R524_REBUILD"):return
    t,x,y=trace(h,r,d,L,dt)
    np.savez_compressed(f,t=t,x=x,y=y)
    print(f,flush=True)
if __name__=='__main__':
    Path('traces').mkdir(exist_ok=True)
    for h in [.5,.25,.125,.0625]:
        for d in directions:
            for r in range(3):run(h,r,d)
    for d in ['y','tilt']:
        for r in range(3):
            run(.25,r,d,960)
            run(.25,r,d,480,.025)
