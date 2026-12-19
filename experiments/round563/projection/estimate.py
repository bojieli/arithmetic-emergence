import sys
sys.path.insert(0,'../../round561/projection')
from once import *
base=Once(empirical)
def solve_rates(u,v):
    bias=base.L[0]*u.real+base.byj[0]*u.imag+base.qj[0]*abs(u)**2+base.Dj[0]*abs(v)**2
    return u-v,u+v,bias,base.c[0]+bias
class Scalar:
    def __init__(self,z,p,n,o,i,m):
        self.z=z[0]
        self.A=(p[0]-n[0])/2
        self.B=i[0]-(p[0]+n[0])/2
        self.C=(p[0]+n[0])/2-self.z
        self.E=o[0]-self.z
        self.U=o[1]
        self.V=o[1]-2*m[1]
    def band(self,s,d,limits):
        def fit(z,x):
            a,b=filter_t(z,limits),filter_t(x,limits)
            return (np.vdot(b,a)/np.vdot(b,b)).conjugate()
        return solve_rates(fit(s-self.z,self.A),fit(d,self.U))
    def short(self,s,d,n=2,diff=True):
        def convert(x):
            return np.diff(x[:n],int(diff),axis=0).reshape(-1)
        Au=np.stack([convert(self.A),convert(self.B)],axis=-1)
        Av=np.stack([convert(self.U),convert(self.V)],axis=-1)
        pinv=np.linalg.pinv(Au)
        v=complex(*np.linalg.lstsq(Av,convert(d),rcond=None)[0])
        x=convert(s-self.z)
        u=complex(*(pinv@x))
        for _ in range(4):
            u=complex(*(pinv@(x-abs(u)**2*convert(self.C)-abs(v)**2*convert(self.E))))
        return (*solve_rates(u,v),*np.linalg.svd(Au,compute_uv=False),*np.linalg.svd(Av,compute_uv=False))
def inputs(path,key,n):
    x=np.load(path)[key]
    assert x.shape==(681,2,2,n) and np.isrealobj(x)
    return [x[:,:,::-1,i].transpose(2,0,1) for i in range(n)]
def run():
    for k in ('variance','intensity','raw'):
        c=Scalar(*inputs('../compact/cal.npz',k,6))
        limits=(-.78,-.56) if k=='raw' else (-.50,-.25)
        for i,(s,d) in enumerate(inputs('../compact/blind.npz',k,5)):
            print(k,i,'band',*c.band(s,d,limits))
            print(k,i,'diff2',*c.short(s,d))
            print(k,i,'both',*c.short(s,d,2,False))
            print(k,i,'snap',*c.short(s,d,1,False))
if __name__=='__main__':run()
