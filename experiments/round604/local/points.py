import numpy as np
from scipy.optimize import least_squares,minimize_scalar
from pathlib import Path
from itertools import product
import sys
sys.path.insert(0,'../../round579/distance')
from estimate import odd,even
P=np.array([[-.5,0,.5,0],[1/3,0,1/3,-2/3],[1/3,0,1/3,1/3],[0,1,0,0.]])
features=lambda u,v:np.r_[even(u,v),odd(u,v)]
def load(D):
    f=[np.load(f'../cpu{D}/template{i}_0.npz') for i in range(16)]
    data=np.stack([q['raw'][400:881] for q in f],axis=-1)
    L,R=[np.array([q[k] for q in f]) for k in ['left','right']]
    a,b=(R+L)/2,(R-L)/2
    E=np.linalg.pinv(even(a,b).T)
    O=np.linalg.pinv(odd(a,b).T)
    points=np.zeros((481,4,15))
    points[:,:,:9]=data@E
    points[:,[0,2],:9]=points[:,[0,2],:9].mean(axis=1,keepdims=True)
    points[:,2,9:]=.5*(data[:,2]-data[:,0])@O
    points[:,0,9:]=-points[:,2,9:]
    rate=np.array([q['net'][1] for q in f])@np.linalg.pinv(even(a,b)[:,:5].T)
    return points,rate
class Model:
 def __init__(self,Ds=(260,270,280,290)):
    self.Ds=np.array(Ds)
    a,b=zip(*[load(D) for D in Ds])
    self.T=np.stack(a)
    self.F=np.stack(b)
 def weights(self,D):
    if len(self.Ds)==1:return np.ones(1)
    v=np.log(self.Ds)
    return np.array([np.prod((np.log(D)-np.delete(v,i))/(q-np.delete(v,i))) for i,q in enumerate(v)])*(self.Ds/D)**3
 def obs(self,x,mat,t=0,mode=None):
    d=mat@x.T
    if mode in ['diff','diff2']:d=np.diff(d,n=1 if mode=='diff' else 2,axis=-1)
    return d.T.ravel()
 def context(self,x,mat,t=0,diff=0,band=None):
    def vec(y):
        v=np.einsum('ij,tjk->tik',mat,y)
        w=np.diff(v,n=diff,axis=0)
        if band:
            f=np.fft.rfftfreq(len(w))*2*np.pi
            z=np.fft.rfft(w*np.hanning(len(w))[:,None,None],axis=0)[(f>band[0])&(f<band[1])]
            w=np.concatenate([z.real,z.imag])
        return w.reshape(-1,y.shape[-1])
    y=vec(x[:,:,None]).ravel()
    A=np.stack([vec(z[t:t+len(x)]) for z in self.T])
    Q,R=np.linalg.qr(np.column_stack(A),mode='reduced')
    Y=Q.T@y
    return Y,R.reshape(len(Y),len(A),15).transpose(1,0,2),np.linalg.norm(y-Q@Y)
 def inputs(self,ctx,D,g,mask=0):
    y,B,_=ctx
    A=np.einsum('i,ijk->jk',self.weights(D),B)
    if mask:
        v=A[:,0]/np.linalg.norm(A[:,0]);y=y-v*(v@y);A=A-np.outer(v,v@A)
    def resid(p):
        u,v=complex(*p[:2]),complex(*p[2:])
        return (A@features(u,v)-y/g)*1e7
    p=least_squares(resid,np.zeros(4)).x
    u,v=complex(*p[:2]),complex(*p[2:])
    c=self.weights(D)@self.F
    value=c@even(u,v)[:5]
    return u-v,u+v,value-c[0],value
 def affine(self,ctx,cols=slice(None)):
    y,B,eps=ctx
    def cost(D):
        A=np.einsum('i,ijk->jk',self.weights(D),B)[:,cols]
        h=np.linalg.lstsq(A,y,rcond=1e-9)[0]
        return np.hypot(np.linalg.norm(A@h-y),eps),h[0]
    D=minimize_scalar(lambda D:cost(D)[0],bounds=(250,305),method='bounded').x if len(self.Ds)>1 else self.Ds[0]
    loss,g=cost(D)
    return D,g,loss
