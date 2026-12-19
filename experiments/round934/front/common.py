import sys
sys.path.insert(0,'../../round925/mixing')
from grow import *
from cell import H as tourpath
from scipy.fft import fftn,ifftn
from scipy.sparse.linalg import eigsh,LinearOperator
period=2.5
def pal():
    word=np.r_[tourpath[:,0],0,tourpath[::-1,0]]
    return T[moves[word[None,:],np.array([0,idx[0,0]])[:,None]].ravel()]
def data(tag):
    if tag=='tour':return tour[None]
    if tag=='pal':return pal()[None]
    if tag=='cube':return T[build(1).transpose(0,3,2,1)]
    if tag=='uniform':return np.ones((1,125,125))*c*c
    raise ValueError
def matrices(tag,k,alpha=0.):
    t=data(tag)
    n=t.shape[1]
    h=period/n
    d=len(t)
    shape=t[0].shape
    m=t[0].size
    phase=np.exp(1j*h*k)
    def op(x):
        y=x.reshape(shape)
        ans=(4*y-sum(y[...,i]for i in ids[:,1:].T))/8
        for ax,a in enumerate(t):
            p=phase if ax==0 else 1
            w=a*(p*np.roll(y,-1,ax)-y)
            ans+=(np.conj(p)*np.roll(w,1,ax)-w)/h**2
        return ans.ravel()
    def group(x):
        y=x.reshape(shape)
        b=t[0]
        return np.sum(b*(np.conj(y)*phase*np.roll(y,-1,0)).imag)/h
    # preconditioner exact homogeneous resolvent
    nu=2*np.pi*np.arange(n)/n
    lam=sum((2/h*np.sin((r+(h*k if i==0 else 0))/2))**2 for i,r in enumerate(np.meshgrid(*([nu]*d),indexing='ij')))
    den=1/(c*c*lam[...,None]+.5+alpha)
    def pre(x):
        y=fftn(x.reshape(shape),axes=tuple(range(d)))
        w=y[(0,)*d].copy()
        y*=den
        y[(0,)*d]=U@((w@U)/(c*c*lam[(0,)*d]+mass+alpha))
        return ifftn(y,axes=tuple(range(d))).ravel()
    return op,group,pre,m
