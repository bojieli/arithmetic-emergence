from pathlib import Path
import numpy as np
from scipy.signal import fftconvolve
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from math import comb
from itertools import combinations
from numpy.polynomial import Polynomial as P
cen=np.arange(205,1762,20)
wave=P([1,0,-1])**4
norm=16/wave(np.arange(-800,801)/800).sum()
def model(q):
    orig=np.load('../../round987/adjoint/kernel_'+q+'.npz')
    new=np.load('../../round994/flat/kernel_'+q+'.npz')
    b,h=[np.vstack([orig[key][0],new[key]]) for key in ['B','H']]
    t=np.arange(-800,801)/800
    g=50*norm*wave.integ()(t)
    e=fftconvolve(b,(norm*wave(t))[None],mode='same',axes=1)
    f=fftconvolve(np.cumsum(h[:,::-1],1)[:,::-1],np.diff(g,prepend=g[0])[None,::-1],mode='same',axes=1)
    return (e+f[:,:e.shape[1]])[:,cen*16]
def pulse(v,t):
    x=np.clip((t[:,None]-cen)/50,-1,1)
    return norm*wave(x)@v,50*norm*(wave.integ()(x)-wave.integ()(-1))@v
def bernstein():
    j=np.arange(155,cen[-1]+50)
    mat=np.zeros((len(j),9,len(cen)))
    tr=np.array([[comb(i,k)/comb(8,k) if k<=i else 0 for k in range(9)]for i in range(9)])
    for d in range(-50,50):
        c=wave(P([d/50,1/50])).coef
        mat[cen+d-155,:,np.arange(len(cen))]=tr@c
    return mat
def peak(v):
    best=0
    for d in np.arange(155,cen[-1]+50,20):
        act=(cen>d-50)&(cen<=d+50)
        f=sum([norm*x*wave(P([(d-i)/50,.4])) for i,x in zip(cen[act],v[act])])
        roots=f.deriv().roots()
        y=roots.real[(abs(roots.imag)<1e-9)&(roots.real>0)&(roots.real<1)]
        best=max(best,max(abs(f(np.r_[0,1,y]))))
    return best
def main():
    m=np.array([model(q)for q in 'lmp'])
    a=np.vstack([np.ones(len(cen)),m[:,1:].reshape(-1,len(cen))])
    a[1:]-=a[1:].mean(1,keepdims=True)
    a/=np.linalg.norm(a,axis=1)[:,None]
    u,s,w=np.linalg.svd(a,full_matrices=False)
    print('scaled singulars',s,'condition',s.max()/s.min())
    assert min(s)>1.e-8
    b=bernstein()
    Y=m[:,0]
    objs=[]
    for i,j in combinations(range(3),2):
        r=Y[i]-Y[j]
        r-=r.mean()
        for inner in [False,True]:
            mat=b.reshape(-1,len(cen)) if inner else np.vstack([b[:,0],b[-1,-1]])
            mat=csr_matrix(np.vstack([mat,-mat]))
            result=linprog(-r/np.linalg.norm(r),A_ub=mat,b_ub=np.ones(mat.shape[0]),A_eq=w,b_eq=np.zeros(len(w)),bounds=(None,None),method='highs',options=dict(primal_feasibility_tolerance=1.e-9,dual_feasibility_tolerance=1.e-9))
            assert result.success
            v=result.x/norm
            scale=peak(v)
            value=r@v*3165.5
            print(i,j,'inner',inner,'microtime',value,'peak',scale,'proj',max(abs(a@v)))
            if inner:objs.append((value/scale,i,j,v/scale))
    gap,i,j,v=max(objs,key=lambda x:x[0])
    # roundoff projection
    v-=w.T@(w@v);v/=peak(v)
    z=m@v*3165.5
    print('optimized',i,j,'gap',gap,'area',v.sum(),'sumabs',sum(abs(v)),'largest coefficient',max(abs(v)),'errors',max(abs(a@v)))
    print('raw and derivatives',z)
    assert abs(v.sum())<1.e-8 and abs(z[:,1:]).max()<1e-5
    t=np.arange(2429)
    vals,H=pulse(v,t)
    assert max(abs(H[t>=1811]))<1.e-8
    H[t>=1811]=0
    vfull=np.zeros(1557);vfull[cen-205]=v
    np.savez('drive.npz',v=vfull,h=H,b=vals,pred=z[:,0],pair=[i,j])
    for q in 'lmp':Path('drive_'+q+'.npz').write_bytes(Path('drive.npz').read_bytes())
if __name__=='__main__':main()
