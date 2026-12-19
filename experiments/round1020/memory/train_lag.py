import sys
sys.path.insert(0,'../../round1017/shape')
from fit import *
lags=[0,1,4,16,64,128]
def inputs(a,p,m):
    y,x=record(a,p,m)
    s=x[:,:,-1]
    u=np.stack([s if not k else s-np.pad(s[:,:-k],((0,0),(k,0))) for k in lags],axis=2)
    v=cumulative_trapezoid(u*u,y[:,:,None],axis=1,initial=0)
    return v[:,late].mean(1),(y-np.arange(len(a)))[:,late].mean(1)*1e6
def design(x,q,spec,short):
    if short:x=x[:,:,1:2]
    if spec:x=(x[:,:,None,:]*np.eye(3)[q,None,:,None]).reshape(len(x),2,-1)
    return x
if __name__=='__main__':
    data=[(group(k),i,*inputs(a,p,m)) for i,q in enumerate('lmp') for k,a,p,m in train(q)]
    g,q,X,Y=map(np.array,zip(*data))
    for short in (True,False):
        best=float('inf')
        for spec,lam in product([False,True],[.0001,.001,.01,.1,1.]):
            x=design(X,q,spec,short)
            pred=np.empty_like(Y)
            for group_id in np.unique(g):
                mask=g==group_id
                pred[mask]=x[mask]@fit(x[~mask],Y[~mask],lam)
            z=stats(Y,pred)
            print(short,spec,lam,z)
            if z[0]<best:
                best=z[0];opt=spec,lam,z,fit(x,Y,lam)
        print('selected',short,opt)
        np.savez(f'lag{int(short)}.npz',spec=opt[0],beta=opt[-1])
