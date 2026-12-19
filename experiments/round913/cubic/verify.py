from grid import *
import ctypes as ct
lib=ct.CDLL('./independent.dylib')
buf=np.ctypeslib.ndpointer(dtype='float64',flags='C_CONTIGUOUS')
lib.solve.argtypes=[ct.c_int,buf,buf,ct.c_double]
def build(n,mode):
    x=np.arange(n)
    f=np.minimum(x,n-x);g=np.maximum(f,np.roll(f,1))
    pos=np.indices((n,n,n))[::-1]
    s=np.array([q[(f[pos[i]]+sum((g if mode=='bond' else f)[pos[j]] for j in range(3)if i!=j))%250]for i in range(3)])
    for i in range(3):
        assert (idx[:,s[i]]==np.roll(s[i],-1,axis=2-i)).any(0).all()
    return s
for n in [8,16,32]:
    for mode in ['bond','site']:
        z=build(n,mode)
        y=[]
        for g in range(N)if n<=16 else [0,25,50,75,100]:
            out=np.zeros(11)
            it=lib.solve(n,np.ascontiguousarray(T[z,g]),out,1e-8)
            assert 0<it<2000
            K=out[:9].reshape(3,3)
            if mode=='bond':
                k,r,_=reduced(n,g)
                assert abs(k*np.eye(3)-K).max()<1e-8
            y.append(K)
        eig=np.sqrt(np.linalg.eigvalsh(np.mean(y,axis=0)))
        print(n,mode,len(y),eig,'mean gap',np.ptp(eig)/np.sqrt((eig**2).mean()),'max anisotropy',np.max(np.ptp(np.linalg.eigvalsh(y),axis=1)),flush=True)
def layer(u):
    # u steps per direction in reflected basis
    a=T[q];b=np.roll(a,-1,axis=0)
    x=np.array([a if i==0 else b for i in u])
    w=1/x.sum(0)
    U=(x*w).mean(1)
    L=np.eye(3)[:,:,None]*x.mean(1)[:,None,:]-(x[:,None,:,:]*x[None,:,:,:]*w).mean(2)+U[:,None,:]*U[None,:,:]/w.mean(0)
    assert np.max(np.ptp(L,axis=-1))<1e-10
    signs=1-2*np.array(u)
    return L[:,:,0]*np.outer(signs,signs)
from itertools import product
v=np.array([layer(x)for x in product([0,1],repeat=3)])
L=np.linalg.inv(np.linalg.inv(v).mean(0));U=v.mean(0)
d=np.ones(3)/np.sqrt(3);e=np.array([1,-1,0])/np.sqrt(2)
print('site Reuss and Voigt',L,U,'speed along diagonal at most',np.sqrt(d@U@d),'transverse at least',np.sqrt(e@L@e))
