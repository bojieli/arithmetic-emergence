# Legendre Galerkin primal and dual. Orthogonal bases from rectangular derivative SVD
import numpy as np
from continuum import A,H
def bases(n,clamped):
    # L^2-orthonormal normalized shifted Legendre polynomials 0..n on [0,1].
    x=np.arange(n+1)
    y=np.sqrt(2*x+1.)
    L=2*np.outer(y,y)*((x[:,None]<x)&((x[:,None]+x)%2==1))
    Q=np.eye(n+1)
    if clamped:
        Q=np.linalg.qr(np.array([y,(-1.)**x*y]).T,'complete')[0][:,2:]
    U,s,V=np.linalg.svd(L@Q,full_matrices=True)
    if not clamped:
        assert s[-1]<1e-9
        s[-1]=0
    return U[:,:len(s)],s,Q@V.T
def calc(n,dual,d=3,return_fields=False):
    # x potential uses H^1_0, H^1 for y,z. Dual flux: x free polynomial, y,z vanish at boundary.
    # dual choose H^1_0 components y,z of degree n+1 with derivative range P_n minus constants.
    if not dual:
        first=bases(n,True);others=bases(n,False)
        L=[first]+[others]*(d-1)
        V=[v for u,s,v in L];U=[u for u,s,v in L]
        k=[s for u,s,v in L]
    else:
        # derivative for x has domain P_{n+1} and range P_n. pad constant domain.
        # flattened divergence equations indexed by 0..n+1 in x, 0..n in y,z.
        first=bases(n+1,False);others=bases(n+1,True)
        U=[first[2]]+[np.pad(others[2],((0,0),(0,1)))]*(d-1)
        V=[np.column_stack((first[0][:,:-1],np.zeros(n+2)))]+[np.column_stack((others[0],np.eye(n+2)[:,0]))]*(d-1)
        k=[first[1]]+[np.append(others[1],0)]*(d-1)
        for t in V[1:]:assert np.max(abs(t.T@t-np.eye(n+1)))<1e-10
    z=np.stack(np.meshgrid(*k,indexing='ij'))
    h=np.sqrt((z*z).sum(0));h[h==0]=1
    unit=z/h
    S=[v.T@u for v,u in zip(V,U)]
    def apply(y):
        a,b=(1/A,1/H) if dual else (A,H)
        o=(a+(b-a)/d)*y
        for i in range(d):
            for j in range(d):
                if i==j:continue
                w=y[j]
                for axis,mat in [(i,S[i].T),(j,S[j])]:
                    w=np.moveaxis(mat@np.moveaxis(w,axis,-1)[...,None],-2,axis)[...,0]
                o[i]+=(b-a)/d*w
        return o
    def project(y):
        v=y.copy()
        if dual:
            for i in range(1,d):np.moveaxis(v[i],i,0)[-1]=0
            for i in range(1,d):v[i,-1]=0
        w=(v*unit).sum(0)*unit
        return v-w if dual else w
    # affine load e_x or D e_x. primal e_x exactly representable for n>=2.
    f=np.zeros_like(z)
    for i in range(d):
        if dual and i>0: continue
        q=[(u if i==j else v)[0]for j,(u,v)in enumerate(zip(U,V))]
        f[i]=np.prod(np.array(np.meshgrid(*q,indexing='ij')),axis=0)
        if not dual:f[i]*=(A if i==0 else 0)+(H-A)/d
    b=project(f if dual else -f)
    r=b;p=b.copy();u=np.zeros_like(b)
    rr=(b*b).sum()
    for _ in range(32):
        w=project(apply(p))
        a=rr/(w*p).sum()
        u+=a*p
        r-=a*w
        new=(r*r).sum()
        if new<1e-20:break
        p=r+new/rr*p;rr=new
    assert abs(project(u)-u).max()<1e-9
    if return_fields:
        out=[]
        for i in range(d):
            w=u[i]
            for j in range(d):
                mat=U[j] if i==j else V[j]
                w=np.moveaxis(mat@np.moveaxis(w,j,-1)[...,None],-2,j)[...,0]
            out.append(w)
        return out
    return (2*(u*f).sum()-(u*apply(u)).sum()) if dual else A+(H-A)/d+2*(u*f).sum()+(u*apply(u)).sum()
if __name__=='__main__':
 for d in [2,3]:
    for n in [3,6,10,16,24,32,48,64]:
        lo,hi=calc(n,True,d),calc(n,False,d)
        assert lo<hi
        if d==2:assert lo<np.sqrt(A*H)<hi
        print(d,n,lo,hi,np.sqrt(lo),np.sqrt(hi),flush=True)
