import sys
sys.path.insert(0,'../../round558/projection')
from dual import *
def filter_t(x,band=(-.50,-.25),real=False):
    if real:x=x.real
    if band is None:return x
    w=np.hanning(681)[:,None]
    freq=np.fft.fftfreq(681)*2*np.pi
    return np.fft.fft(x*w,axis=0)[(freq>band[0])&(freq<band[1])]
class Once(Dual):
    def __init__(self,reader):
        super().__init__(reader)
        d,opp=dipole(reader)
        self.d=d
        self.qj=(reader('mirror')[1]+reader('minus')[1])/2-self.c
        self.byj=reader('ii')[1]-self.c-self.qj
        self.Dj=opp-self.c
    def run(self,s,d,j=0,band=(-.50,-.25),r=slice(None),real=False):
        def fit(z,t):
            a,b=[filter_t(x[:,r].reshape((681,-1)),band,real) for x in [z,t]]
            return np.conj(np.vdot(b,a)/np.vdot(b,b))
        u=fit(s-self.z[:,:,j],self.template[:,:,j])
        v=fit(d,self.d[:,:,j])
        bias=self.L[j]*u.real+self.byj[j]*u.imag+self.qj[j]*abs(u)**2+self.Dj[j]*abs(v)**2
        return u-v,u+v,bias,bias+self.c[j]
if __name__=='__main__':
    f=np.load('../compact/blind.npz')
    assert f['s'].shape==f['d'].shape==(681,2,5)
    for reader in (empirical,projected):
        c=Once(reader)
        for i in range(5):
            for k,opt in [('full',{}),('real',dict(real=True)),('inner',dict(r=0)),('outer',dict(r=1))]:
                print(reader.__name__,i,k,*c.run(f['s'][:,:,i],f['d'][:,:,i],**opt))
