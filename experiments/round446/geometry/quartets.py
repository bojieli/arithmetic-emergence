import numpy as np
from itertools import product

# Real x,z invariant block with the same lightest gap as the complete cell
nodes=list(product(range(5),repeat=2))
M=np.zeros((25,25))
for i,(x,z) in enumerate(nodes):
    for j in [nodes.index(((x+1)%5,z)),nodes.index((x,(z+x)%5))]:
        M[i,i]+=1/8;M[j,j]+=1/8;M[i,j]-=1/8;M[j,i]-=1/8
l,U=np.linalg.eigh(M)
m2=l[1]
u=U[:,1]
g=(u*u)@M@(u*u)/8
print('gap² and direct contact',m2,g)
assert abs(m2-.129194001357)<1e-10 and g>1e-6
def d2(x,h):
    if h==0:return x*x
    s=np.sin(x*h/2)
    return 4*s*s*(1+s*s/3)/(h*h)
def E(k,h):
    return np.sqrt(m2+np.sum(d2(k,h),axis=-1))
def P(k,h):
    if h==0:return k
    return np.sin(h*k)*(4-np.cos(h*k))/(3*h)
def pair(t,r):
    return np.stack([t/2+r,t/2-r],axis=1)
def total(k,h):
    return np.sum(E(k,h),axis=1)
B=M@(u*u)+2*m2*u*u
D=3*(u*u)@M@(u*u)
def V(x):
    z=2*x+x*x
    return z@M@z/8
def grad(x):
    return (1+x)*(M@(2*x+x*x))/2
print('vertex finite difference errors',np.max(abs(grad(u)+grad(-u)-B)),abs(12*(V(u)+V(-u)-m2)-D))
assert np.max(abs(grad(u)+grad(-u)-B))<1e-12 and abs(12*(V(u)+V(-u)-m2)-D)<1e-12
def tree(k,q,h):
    c=np.concatenate([k,-q],axis=1)
    w=np.concatenate([E(k,h),-E(q,h)],axis=1)
    delta=np.sum(d2(c[:,0:1,:]+c[:,1:,:],h),axis=2)-(w[:,0:1]+w[:,1:])**2
    denom=l[None,None,:]+delta[:,:,None]
    good=np.min(abs(denom),axis=(1,2))>.01
    return good,D-np.sum((U.T@B)**2/denom,axis=(1,2))
rng=np.random.default_rng(446)
N=500
A=rng.uniform(-.8,.8,size=(N,3))
R=rng.uniform(-.6,.6,size=(N,3))
n=rng.normal(size=(N,3))
n/=np.linalg.norm(n,axis=1)[:,None]
for t in [np.zeros_like(A),A]:
    print('zero total k',np.max(abs(t))==0,'h, energy & momentum errors, RMS charge error, order')
    k=pair(t,R)
    last=None
    for h in [0,.8,.4,.2,.1,.05,.025]:
        target=total(k,h)
        a=np.zeros(N)
        b=a+2.
        assert np.all(total(pair(t,b[:,None]*n),h)>target)
        for i in range(56):
            y=(a+b)/2
            mask=total(pair(t,y[:,None]*n),h)>target
            b=np.where(mask,y,b);a=np.where(mask,a,y)
        q=pair(t,y[:,None]*n)
        d=np.sum(P(k,h)-P(q,h),axis=1)
        error=np.sqrt(np.mean(np.sum(d*d,axis=1)))
        emax=np.max(abs(total(q,h)-target))
        pmax=np.max(abs(np.sum(k-q,axis=1)))
        assert emax<1e-12 and pmax<1e-12
        print(h,'%.2g %.2g %.6g'%(emax,pmax,error),'-' if not last or not error else '%.5f'%np.log2(last/error))
        good,coef=tree(k,q,h)
        ok=good & (abs(coef)>1.e-6)
        if np.max(abs(t))>0:
            print('  nonsingular, nonzero, median |A|, median |ΔP|',sum(good),sum(ok),np.median(abs(coef[ok])),np.median(np.linalg.norm(d[ok],axis=1)))
        if h:last=error
print('fixed quartet h, r, energy residual, ΔP, amplitude, nonsingular')
for h in [.4,.2,.1,.05,.025,0.]:
    k=np.array([[[.75,0.,0.],[.25,0.,0.]]])
    a=(total(k,h)[0]/2)**2-m2-d2(.5,h)
    r=np.sqrt(a) if h==0 else 2*np.arcsin(np.sqrt(a*h*h/2/(1+np.sqrt(1+a*h*h/3))))/h
    q=np.array([[[.5,r,0.],[.5,-r,0.]]])
    good,coef=tree(k,q,h)
    print(h,r,total(k,h)[0]-total(q,h)[0],np.sum(P(k,h)-P(q,h),axis=1)[0,0],coef[0],good[0])
