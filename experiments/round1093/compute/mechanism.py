from score import *
import numpy as np
ns=len(list(Path('alt').glob('?.log')))
x=load('main')
u=np.concatenate([np.load(f'alt/{j}_main.npy')for j in range(ns)])[:,:88,:,0,16:]
def effects(x):
    a=x.mean(1)
    b,c=[np.mean(x*sign[None,:,i,None],axis=1)for i in range(2)]
    d=np.mean(x*Y[None,:,None],axis=1)
    return a,b,c,d
def one(x):
    a,b,c,d=effects(x[:24])
    mu,w=fit(x[:24]);w/=np.linalg.norm(w)
    sig=.002
    avg=d.mean(0)
    noise=(a-mu).T@(a-mu)+b.T@b+c.T@c+(d-avg).T@(d-avg)
    h=np.linalg.solve(noise/len(a)+sig**2*np.eye(len(mu)),avg)
    assert abs(h@w/np.linalg.norm(h)-1)<1e-8
    u=h/np.linalg.norm(h)
    a,b,c,d=effects(x[24:])
    ab=(a-mu)@u
    y=b@u;z=c@u;dr=d@u
    marg=dr[:,None]+ab[:,None]*Y[None,:]+y[:,None]*sign[None,:,1]+z[:,None]*sign[None,:,0]
    assert abs(ndtr(marg/sig).mean()-score(x).mean())<1e-8
    return [np.linalg.norm(d.mean(0)),dr.mean()/sig,dr.std()/sig,np.sqrt(np.mean(ab**2))/sig,np.sqrt(np.mean(y**2+z**2))/sig,ndtr(dr/sig).mean(),ndtr((marg-ab[:,None]*Y[None,:])/sig).mean(),ndtr(marg/sig).mean(),np.linalg.norm(d.mean(0))/sig]
r=np.array([one(z)for z in x]+[one(z)for z in u])
print('ID signalNorm projectedMean projectedSD baseRMS bitRMS parityOnly baseRemoved full nonlinearSNR')
for j in range(0,len(r),8):
    print(j,'to',j+7,*np.round(r[j:j+8].mean(0),5))
for j in [8,33,47,50,55]:
    print(j,*np.round(r[j],5))
