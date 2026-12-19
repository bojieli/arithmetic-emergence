from score import *
from scipy.optimize import least_squares
def solve(tag,p=2000,q=20000):
    a,_=load(tag)
    at=a[p:q]
    w=np.polyfit(at[:,0],np.unwrap(np.angle(at[:,1]+1j*at[:,2])),1)[0]
    Y=np.fft.fft(at[:,10:].reshape(-1,25,5),axis=-1)[:,:,4]/5
    t=at[:,0];t=t-t.mean()
    modes=[]
    for label in ('0_0.02131','0_0.02182'):
        m=np.load('../../round662/engineered/basis_weak_1_0.05_'+label+'.npz')
        modes.append(m)
    V=np.stack([m['x'][6] for m in modes])
    F0=np.array([m['z'].imag-2*w for m in modes])
    win=np.hanning(len(t));win/=win.sum()
    def analysis(x):
        ff=F0+1.e-5*x
        A=np.exp(1j*t[:,None]*ff)
        Yw=A.conj().T*win
        gram=Yw@A
        C=np.linalg.solve(gram,Yw@Y)
        return C,A,ff
    def fun(x):
        C,A,ff=analysis(x)
        B=np.exp(1j*t[:,None]*F0)
        resid=(Y-A@C)@V.conj().T
        score=(B.conj().T*(win*t))@resid
        val=np.diag(score)*np.exp(-1j*np.angle(np.diag(C@V.conj().T)))
        return val.imag
    res=least_squares(fun,[0.,0.],bounds=(-8,8))
    C,A,ff=analysis(res.x)
    coeff=np.abs(np.diag(C@V.conj().T))
    cosine=coeff/np.linalg.norm(C,axis=1)
    print(tag,p,q,'delta',res.x,'freq',ff+2*w,'amp',coeff,'cosines',cosine,'target overlap',abs(V[0]@V[1].conj()))
    return coeff
if __name__=='__main__':
 import sys
 for tag in (sys.argv[1:] or ['zero','weak','common','archive','coarse']):
    for p,q in [(2000,20000),(2000,11000),(11000,20000)]:solve(tag,p,q)
