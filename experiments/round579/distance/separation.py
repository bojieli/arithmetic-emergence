from estimate import *
from itertools import combinations
def subspace(model,r=slice(None),t=slice(None)):
    A=np.diff(model.X[t,r],axis=0).reshape(-1,2,16)
    even=A[:,1]@model.Q
    odd=A[:,0]@model.P
    intercept=np.stack([np.zeros(len(even)),even[:,0]],axis=1).ravel()
    T=np.zeros((len(odd),2,14))
    T[:,0,:6]=odd
    T[:,1,6:]=even[:,1:]
    return intercept,T.reshape(-1,14)
def compare(models,**kw):
    coords={D:subspace(m,**kw) for D,m in models.items()}
    results={}
    for a,b in combinations(coords,2):
        xa,A=coords[a]
        xb,B=coords[b]
        d=xb-xa
        Y=np.column_stack([A,B])
        delta=d-Y@np.linalg.lstsq(Y,d,rcond=None)[0]
        results[a,b]=np.linalg.norm(delta)
        print(a,b,'unconstrained affine gap',np.linalg.norm(delta),'RMS',np.linalg.norm(delta)/len(d)**.5,'intercept gap',np.linalg.norm(d))
    return results
if __name__=='__main__':
    models={D:Project(path) for D,path in folders.items()}
    for nm in ['primary','r20','r40','short']:
        print(nm);compare(models,**variants[nm])
