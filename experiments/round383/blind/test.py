import numpy as np
from math import isqrt,gcd
from numpy.fft import fft,ifft
rng=np.random.default_rng(383)
D=128**2
def rand(n): return rng.normal(size=n)+1j*rng.normal(size=n)
def unit(x):return x/np.linalg.norm(x)
def truth(n):return all(n%j for j in range(2,isqrt(n)+1))
def observer(abc):
    a,b,c=abc
    score=np.linalg.eigvalsh([[1,a,b],[a.conjugate(),1,c],[b.conjugate(),c.conjugate(),1]])[0]
    return bool(score<1e-10),float(score)
def basis(d,dense=False):
    if dense:
        u=np.linalg.qr(rand((d,d)))[0]
        return lambda x,inv=False:(u.conj().T if inv else u)@x
    phases=np.exp(2j*np.pi*rng.random((2,d)))
    perm=rng.permutation(d)
    invperm=np.argsort(perm)
    def f(x,inv=False):
        if inv:return (ifft(phases[1].conj()*x,norm='ortho')*phases[0].conj())[invperm]
        return phases[1]*fft(phases[0]*x[perm],norm='ortho')
    return f
def direct(n,field=False):
    # Each rectangle initiated at x=0, y=0. Increment counter repeatedly on northward legs.
    m=np.zeros((n,n,n,n))
    for a in range(n):
        t=0
        for b in range(n):
            if field: # GF(4) in the basis 1,t, t^2=t+1
                at=((a<<1)^7) if a&2 else a<<1
                prod=(a if b&1 else 0)^(at if b&2 else 0)
                for z in range(n):m[a,z^prod,b,z]=1
            else:
                for z in range(n):m[a,(z+t)%n,b,z]=1
                t=(t+a)%n
    return m.reshape(n*n,n*n)/np.sqrt(n)
def fast(n):
    a=np.arange(n)
    row=(a[:,None]*a[None,:])%n
    def f(x,adj=False):
        y=fft(x[:n*n].reshape(n,n),axis=1,norm='ortho')
        u=(ifft if adj else fft)(y,axis=0,norm='ortho')[row,a]
        out=np.zeros_like(x)
        out[:n*n]=ifft(u,axis=1,norm='ortho').ravel()
        return out
    return f
def masked(f,U,V,gain=1,noise=0):
    def resp(x,adj=False):
        before,after=(V,U) if adj else (U,V)
        y=after(f(before(x,True),adj))*(np.conj(gain) if adj else gain)
        if noise:y+=noise*np.linalg.norm(y)*unit(rand(y.size))
        return y
    return resp
def overlaps(f,x):
    y=unit(f(x))
    z=unit(f(f(y,True)))
    w=unit(f(f(z,True)))
    return np.array([np.vdot(y,z),np.vdot(y,w),np.vdot(z,w)])
maxerr=0.
for n in range(2,25):
    m=direct(n);d=n*n
    fn=lambda x,adj=False:(m.T if adj else m)@x
    u,v=basis(d,True),basis(d,True)
    x=unit(rand(d))
    g=10**rng.uniform(-2,2)*np.exp(1j*rng.uniform(-np.pi,np.pi))
    a=overlaps(fn,x)
    b=overlaps(masked(fn,u,v,g),u(x))
    c=overlaps(masked(fast(n),u,v,g),u(x))
    maxerr=max(maxerr,np.max(abs(a-b)),np.max(abs(a-c)))
    assert observer(b)[0]==truth(n)
    assert np.max(abs(fast(n)(x)-m@x))<1e-11
    assert np.max(abs(fast(n)(x,True)-m.T@x))<1e-11
print('direct dense tests',23,'max overlap error',maxerr,flush=True)
assert maxerr<1e-11
results={s:[] for s in (0,1e-7,1e-5,1e-3)}
for n in rng.permutation(np.arange(2,129)):
    f=fast(n)
    for trial in range(3):
        u,v=basis(D),basis(D)
        x=unit(rand(D))
        g=10**rng.uniform(-2,2)*np.exp(1j*rng.uniform(-np.pi,np.pi))
        for s in results:
            label,score=observer(overlaps(masked(f,u,v,g,s),x))
            results[s].append([n,trial,truth(n),label,score])
for s,z in results.items():
    z=np.array(z)
    np.savetxt('trials-'+str(s)+'.txt',z,fmt='%d %d %d %d %.12g')
    p=z[:,2]==1
    print('noise',s,'prime true/total',int(z[p,3].sum()),sum(p),'composite true/total',int(sum(1-z[~p,3])),sum(~p),'max prime min composite',max(z[p,4]),min(z[~p,4]),flush=True)
    if s==0:assert np.all(z[:,2]==z[:,3])
n=6
x=rand((n,n)); x[:,[2,3,4]]=0
x=ifft(x,axis=1).ravel()
print('n=6 incomplete harmonics label',observer(overlaps(fast(n),x)))
assert observer(overlaps(fast(n),x))[0]
for field in (False,True):
    M=direct(4,field)
    obs=observer(overlaps(lambda x,adj=False:(M.T if adj else M)@x,rand(16)))
    print('n=4 field',field,'observer',obs);assert obs[0]==field
