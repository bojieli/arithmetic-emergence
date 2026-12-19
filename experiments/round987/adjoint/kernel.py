from source import *
def parts(t,s,end=1811):
    t=(t-end)/s+707
    X=[]
    for t0,w,h in [(190,.6,70),(357,-1,50),(542,.4,90)]:
        y=np.zeros((2,len(t)))
        for t1,sign in [(t0,-w),(t0+120,w)]:
            u=np.clip((t-t1)/h+.5,0,1)
            y[0]+=sign*u**3*(10+u*(-15+6*u))
            y[1]+=sign*s*(h*u**4*(2.5+u*(-3+u))+np.maximum(t-t1-h*.5,0))
        X.append(y)
    return np.array(X)
class Kernel:
    def __init__(self,q):
        k=np.load(f'kernel_{q}.npz')
        self.b=np.pad(k['B'],((0,0),(0,len(k['H'][0])-len(k['B'][0]))))
        self.a=k['H']
        self.t=np.arange(self.b.shape[1])/16
        self.r=self.b+(np.cumsum(self.a[:,::-1],axis=1)[:,::-1]-.5*self.a)/16
        self.r[:,0]=self.b[:,0]+self.a[:,1:].sum(1)/32
    def split(self,s,end=1811):
        x=parts(self.t,s,end)
        return (x[:,0]@self.b.T+x[:,1]@self.a.T)*1e6*E
    def residuals(self,q,s):
        z=trace(q,s)['p']
        expected=np.einsum('ijk,jk->i',np.load(f'obs_{q}.npy'),z[:2177])*E*1e6
        d=self.split(s);pred=d.sum(0)
        fs=parts(self.t,s)[:,0].sum(0)
        print(q,s,'predicted raw corrected',pred,'error',pred-expected,'quadrature minus exact',self.r@fs*1e6*E-pred)
        print('parts',d.T.round(3),'age contributions beyond unit', (d.T-fs_factor(s)).round(3))
        return max(abs(pred-expected))
def fs_factor(s):return np.array([-.6,1,-.4])*120*E*1e6*s
if __name__=='__main__':
    for q in sys.argv[1]:
        k=Kernel(q)
        print('max error',max(k.residuals(q,s)for s in (1,2,3)))
