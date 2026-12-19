from layer import *
from itertools import product
for maxjump in [0,1,2]:
    v=np.stack([layer(x)for x in product(range(maxjump+1),repeat=3)])
    print('iid phases in [0,k]',maxjump,'local largest ptp of entries across labels',np.max(np.ptp(v,axis=1)))
    print('Voigt min mean max',np.quantile(np.trace(v,axis1=2,axis2=3).mean(0)/3,[0,.5,1]),'Reuss min mean max',np.quantile(3/np.trace(np.linalg.inv(v),axis1=2,axis2=3).mean(0),[0,.5,1]))
# iid phases on all 250 positions. Independent of common shift.
m=32768
rng=np.random.default_rng(921)
s=rng.integers(250,size=(m,3))
for j in [0,34,84]:
    out=[]
    for block in np.array_split(s,m//256):
        v=T[q[(block[:,:,None]+np.arange(len(q)))%len(q)],j]
        w=1/v.sum(1)
        x=(v*w[:,None,:]).mean(2)
        K=np.eye(3)*v.mean(2)[:,:,None]-np.einsum('nik,njk,nk->nij',v,v,w)/len(q)+x[:,:,None]*x[:,None,:]/w.mean(1)[:,None,None]
        out.append(np.column_stack((np.trace(K,axis1=1,axis2=2)/3,np.trace(np.linalg.inv(K),axis1=1,axis2=2)/3)))
    y=np.vstack(out)
    print('iid full phases',j,y[:,0].mean(),1/y[:,1].mean(),y.std(0)/np.sqrt(m))
