from estimate import *
from scipy.optimize import minimize_scalar
import json
def feat(p):
 u,v=complex(*p[:2]),complex(*p[2:])
 return np.r_[even(u,v),odd(u,v)]
def params(case):
 a,b=[complex(*case[k]) for k in ['left','right']]
 u,v=(a+b)/2,(b-a)/2
 return np.array([u.real,u.imag,v.real,v.imag])
def model(d):
 x=Project(Path(f'../cpu{d}'))
 y=x.X[:481];T=np.zeros((481,4,15))
 T[...,:9]=y@x.Q
 T[:,0,:9]=T[:,2,:9]=.5*(T[:,0,:9]+T[:,2,:9])
 T[:,2,9:]=.5*(y[:,2]-y[:,0])@x.P;T[:,0,9:]=-T[:,2,9:]
 return T,x.coef
def dev():
 return [dict(distance=260,**p) for p in json.load(open('prior563.json'))['cases']],np.load('dev.npz')['raw']
def known():
 p,x=dev()
 return p+json.load(open('archive.json'))['cases'],np.concatenate([x,np.load('archive.npz')['raw']],axis=-1)
class Response:
 def __init__(self,ds=(260,270,280,290)):
    self.ds=np.array(ds)
    T,F=zip(*(model(d) for d in ds))
    self.T=np.stack(T)
    self.F=np.stack(F)
 def weights(self,d):
    r=1/self.ds;v=1/d
    return np.array([np.prod((v-np.delete(r,i))/(q-np.delete(r,i))) for i,q in enumerate(r)])
 def obs(self,d):return np.einsum('i,ijkl->jkl',self.weights(d),self.T)
 def correct(self,labels,y,order):
    residual=np.stack([y[...,i]-self.obs(c['distance'])@feat(params(c)) for i,c in enumerate(labels)])
    coords=lambda x: np.array([((x-275)/15)**k for k in range(order+1)])
    cf=np.linalg.pinv(np.array([coords(c['distance']) for c in labels]))@residual.reshape(len(labels),-1)
    for j,d in enumerate(self.ds):
        q=(coords(d)@cf).reshape(481,4)
        q[:,0]=q[:,2]=(q[:,0]+q[:,2])/2
        self.T[j,:,:,0]+=q
