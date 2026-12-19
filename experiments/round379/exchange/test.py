import numpy as np
rng=np.random.default_rng(379)
def unit(n):
    a=rng.normal(size=(n,3))
    return a/np.linalg.norm(a,axis=1)[:,None]
def pair(v):
    def line(w):
        x=np.c_[np.ones(len(w)),w]
        E=(1-(w*w).sum(axis=1))**-.5
        return (x[:,:,None]*x[:,None,:])*(E/(1-w[:,2]))[:,None,None]
    return line(v)+line(-v)
def scatter(u,n=4096):
    return pair(u*unit(n))-pair(u*unit(n))
def features(t):
    return t[:,[0,0,0,1,2,1],[0,1,2,1,2,2]]
def kernel(t,law):
    A,B,C,D=law
    r=t[:,0,0]; p=t[:,0,1:]; S=t[:,1:,1:]
    h=S.trace(axis1=1,axis2=2)
    return abs(r)**2+2*A*(r.conj()*h).real+B*(abs(p)**2).sum(1)+C*abs(h)**2+D*(abs(S)**2).sum((1,2))
def law(d,b=0):
    return d-1,-2*d,1-d+b,d-b
def form(t,d,b=0):
    r=t[:,0,0]; p=t[:,0,1:3]; S=t[:,1:3,1:3]; h=S.trace(axis1=1,axis2=2)
    tt=S-h[:,None,None]*np.eye(2)/2
    return 2*b*((r.conj()*h).real-(abs(p)**2).sum(1))+(d-b)*(abs(tt)**2).sum((1,2))+(1-d/2+b/2)*abs(h)**2
def axial(u):
    x,y,z=pair(u*np.eye(3))
    a=z-(x+y)/2
    return a/a[0,0]
def rank(t):
    s=np.linalg.svd(features(t),compute_uv=False)
    return sum(s>1e-10*s[0]),s[-1]/s[0]
F=scatter(.2)
for u in [.2,.200001,.201,.22,.31,.8]:
    H=scatter(u)
    print('speed, rank single, combined, ratio',u,rank(H),rank(np.r_[F,H]))
    a=axial(.2); b=-axial(u)*1.46/(1.5-u*u)
    p=np.linspace(0,np.pi,18001)
    val=kernel(a+np.exp(1j*p[:,None,None])*b,law(1,-.2))
    if u>.2:
        print('coherent, incoherent, last negative deg',val[0],val[9000],np.degrees(p[val<0][-1]))
        assert val[0]<0<val[9000]
    assert rank(H)[0]==5 and rank(np.r_[F,H])[0]==(5 if u==.2 else 6)
S=np.concatenate([scatter(u) for u in [.1,.2,.31,.5,.8]])
print('isolated impostor min',kernel(S,law(1,-.2)).min())
assert kernel(S,law(1,-.2)).min()>=-1e-10
T=S[:10240]+S[10240:]*(rng.normal(size=(10240,1,1))+1j*rng.normal(size=(10240,1,1)))
err=np.max(abs(T[:,0]-T[:,3]))
print('conservation',err)
assert err<1e-10
for d,b in [(0,0),(.5,0),(1,0),(2,0),(1,-.2),(1,.2),(-.2,0),(2.2,0)]:
    v=kernel(T,law(d,b))
    err=np.max(abs(v-form(T,d,b)))
    print('d b min countnegative maxerr',d,b,v.min(),(v < -1e-10).sum(),err)
    assert err<1e-10
def lift(z):
    r,x,y,a,b,c=z
    return np.array([[r,x,y,r],[x,a,c,x],[y,c,b,y],[r,x,y,r]])
Z=np.eye(6)
for l in [law(0),law(1),law(2),law(1,-.2),law(1,.2),law(-.2),law(2.2),(2,-6,-2,4)]:
    def q(z):return kernel(lift(z)[None],l)[0]
    M=np.array([[(q(x+y)-q(x-y))/4 for x in Z] for y in Z])
    print(l,'eigenvalues',np.linalg.eigvalsh(M).round(7))
