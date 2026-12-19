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
def model(q,loaded):
    orig=np.load('../../round987/adjoint/kernel_'+q+'.npz')
    new=np.load('../../round994/flat/kernel_'+q+'.npz')
    b,h=[np.vstack([orig[key][0],new[key]]) for key in ['B','H']]
    if loaded:
        data=np.load("../../round1002/restore/kernel_"+q+".npz")
        b,h=data["B"],data["H"]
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
if __name__=='__main__':
    m=np.array([[model(q,loaded) for q in 'lmp'] for loaded in (False,True)])
    a=np.vstack([np.ones(len(cen)),m[:,:,1:].reshape(-1,len(cen))])
    a[1:]-=a[1:].mean(1,keepdims=True)
    a/=np.linalg.norm(a,axis=1)[:,None]
    u,s,w=np.linalg.svd(a,full_matrices=False)
    print('rank, condition',len(s),s.max()/s.min())
    assert s.min()>1.e-9
    b=bernstein()
    gap=m[:,0,0]-m[:,2,0]
    gap-=gap.mean(1,keepdims=True)
    for inner in (False,True):
        A=b.reshape(-1,len(cen)) if inner else np.vstack([b[:,0],b[-1,-1]])
        mat=np.vstack([A,-A,-gap*1.e4])
        mat=csr_matrix(np.column_stack([mat,np.r_[np.zeros(2*len(A)),1,1]]))
        sol=linprog(np.r_[np.zeros(len(cen)),-1],A_ub=mat,b_ub=np.r_[np.ones(2*len(A)),0,0],A_eq=np.column_stack([w,np.zeros(len(w))]),b_eq=np.zeros(len(w)),bounds=(None,None),method='highs',options=dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9))
        assert sol.success
        v=sol.x[:-1]/norm
        print('inner',inner,'paired gaps',gap@v*3165.5,'peak',peak(v))
    v-=w.T@(w@v)
    v/=peak(v)
    z=m@v*3165.5
    print('area, scaled null, max feature',v.sum(),abs(a@v).max(),abs(z[:,:,1:]).max())
    print('raw targets stripped loaded W M P',z[:,:,0],'gaps',gap@v*3165.5)
    assert abs(v.sum())<1.e-8 and abs(z[:,:,1:]).max()<1e-5
    t=np.arange(2429)
    vals,H=pulse(v,t)
    assert max(abs(H[t>=1811]))<1.e-8
    H[t>=1811]=0
    np.savez('drive.npz',v=v,h=H,b=vals,pred=z[:,:,0])
