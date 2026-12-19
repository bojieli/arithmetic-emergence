from run import *
from itertools import product
def group(key):
    if key.startswith('s') and key[1].isdigit():return 0
    if key in ['d0','d1']:return 1
    if key=='d2':return 2
    return 3
def agg(y,x):
    z=np.einsum('sti,stj->stij',x,x)
    b=cumulative_trapezoid(z,y[:,:,None,None],axis=1,initial=0)[:,late].mean(1)
    truth=(y-np.arange(y.shape[1]))[:,late].mean(1)*1.e6
    return b,truth
def basis(name):
    a={'diag':5,'all':5,'diag6':6,'all6':6}
    if name in a:
        n=a[name]
        return np.triu_indices(n) if name.startswith('all') else np.diag_indices(n)
    k=int(name);return ([k],[k])
def trainset():
    data=[]
    for q in 'lmp':
        for key,a,p,m in train(q):
            y,x=record(a,p,m)
            b,t=agg(y,x)
            data.append((group(key),'lmp'.index(q),b,t))
    return list(map(np.array,zip(*data)))
def matrix(X,q,name,specific):
    i,j=basis(name)
    x=X[:,:,i,j]
    if specific:
        x=(x[:,:,None,:]*np.eye(3)[q,None,:,None]).reshape(len(X),2,-1)
    return x
def fit(x,Y,lam):
    z=x.reshape(2*len(x),-1)
    norm=np.maximum(np.mean(z*z,0)**.5,1.e-30)
    r=z/norm
    t=np.repeat(Y.mean(1),2)
    return np.linalg.solve(r.T@r+len(z)*lam*np.eye(z.shape[1]),r.T@t)/norm
def rms(x):return np.mean(x*x)**.5
def stats(Y,U):
    raw=Y.mean(1)
    even=(Y-U).mean(1)
    err=np.diff(U,axis=1).ravel()/2
    return np.array([np.hypot(rms(even),rms(err)),rms(even),rms(err),rms(raw),rms(Y),rms(Y-U)])
def search(data,names):
    g,q,X,Y=data
    vals=[]
    for name,spec,lam in product(names,[False,True],[.0001,.001,.01,.1,1.]):
        x=matrix(X,q,name,spec)
        pred=np.empty_like(Y)
        for k in np.unique(g):
            sel=g==k
            beta=fit(x[~sel],Y[~sel],lam)
            pred[sel]=x[sel]@beta
        sc=stats(Y,pred)
        vals.append((sc[0],name,spec,lam,sc,pred))
    vals.sort(key=lambda r:r[0])
    print('top CV objective, rms even, odd leakage, raw even, raw single, new single')
    for _,n,s,l,z,p in vals[:6]:print(n,s,l,z.round(3))
    _,n,s,l,z,p=vals[0]
    for k in np.unique(g):print('fold',k,stats(Y[g==k],p[g==k]).round(3))
    x=matrix(X,q,n,s)
    beta=fit(x,Y,l)
    print('fit',n,s,l,'beta',beta)
    return dict(name=n,specific=s,lam=l,beta=beta)
if __name__=='__main__':
    data=trainset()
    for model,names in [('shape',['diag','all','0','1','2','3','4']),('scalar',['diag6','all6','5'])]:
        print('panel',model)
        np.savez(model+'.npz',**search(data,names))
