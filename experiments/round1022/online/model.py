import numpy as np
from pathlib import Path
import sys
sys.path.insert(0,'../../round1017/shape')
from fit import train,emit,ref,group
sys.path.insert(0,'../../round989/adversarial')
from design import primitive
E=.0031655
def target(key,t):
    if key.startswith('s') and key[1].isdigit():
        s=int(key[1]);u=155+(t-155)/s
        z=np.zeros(len(t))
        for t0,g,w in [(190,.6,70),(357,-1,50),(542,.4,90)]:
            for start,sign in [(t0,-g),(t0+120,g)]:
                x=np.clip((u-start)/w+.5,0,1)
                z+=sign*x**3*(10+x*(-15+6*x))
        return z*E
    elif key.startswith('d'):
        i=int(key[1])
        return np.load('../../round989/adversarial/weights.npy')[i]@primitive(t,i)[:,1]*E
    return np.load('../../round999/common/drive.npz')['b'][t]*E
def indices(n,name,seed):
    if name=='dense':return np.arange(n)
    if name=="random":
        h=np.r_[0,np.cumsum(np.random.default_rng(seed).integers(1,5,n))]
        return h[h<n]
    if name=='coherent':
        i=np.arange(n)
        h=np.r_[0,np.cumsum(np.clip(np.rint(2.5+1.65*np.sin(i/30.1)).astype(int),1,4))]
        return h[h<n]
    return np.arange(0,n,int(name))
def local(z,r):
    y,x=emit(z,r)
    if np.min(np.diff(y))<=0:raise ValueError('phase alias')
    scalar=z.mean(1)
    s=x[:,-1]/(1+scalar-x[:,-1])
    return y,np.column_stack([s,x[:,:5]])
lags=[[],[1,4,16],[4,16,64,128],[1,2,4,8,16,32,64,128]]
def regressors(y,x,scheme):
    f=[x]
    for d in lags[scheme]:
        # age monotone, queries at strictly earlier ages, interpolate with latest right endpoint up to current
        f.append(x-np.stack([np.interp(y-d,y,row)for row in x.T],1))
    return np.column_stack(f)
def corpus():
    for k,q in enumerate('lmp'):
        for i,(key,a,p,m) in enumerate(train(q)):
            r=ref(a);t=np.arange(len(a));b=target(key,t)
            for sign,z in [(1,p),(-1,m)]:
                for name in ['dense','random']:
                    ix=indices(len(t),name,1009+i+40*k)
                    y,x=local(z[ix],r)
                    yield k,group(key),y,x,sign*b[ix]-x[:,0]
def matrices(data,scheme):
    records=[]
    for q,g,y,x,u in data:
        h=regressors(y,x,scheme)
        mat=np.column_stack([h,u])
        records.append((q,g,mat.T@mat/len(y)))
    return map(np.array,zip(*records))
def fit(M,lam):
    s=np.maximum(np.sqrt(np.diag(M)[:-1]),1.e-15)
    Z=M[:-1,:-1]/np.outer(s,s)
    return np.linalg.solve(Z+lam*np.eye(len(Z)),M[:-1,-1]/s)/s
def select(data):
    rows=[]
    for j in range(len(lags)):
        Q,G,M=matrices(data,j)
        for spec in [False,True]:
            for reg in [.000001,.0001,.01,.1]:
                err=0
                for g in range(4):
                    for q in range(3):
                        ii=(G!=g)&((Q==q) if spec else True)
                        beta=np.r_[fit(M[ii].mean(0),reg),-1.]
                        err+=beta@M[(G==g)&(Q==q)].sum(0)@beta
                v=(err/len(M))**.5/E*100
                rows.append((v,j,spec,reg))
    print('CV',sorted(rows)[:8])
    for suffix,options in [('fit',rows),('current',[r for r in rows if not r[1]])]:
        score,j,spec,reg=min(options)
        Q,G,M=matrices(data,j)
        beta=np.stack([fit(M[Q==q].mean(0) if spec else M.mean(0),reg)for q in range(3)])
        print(suffix,score,j,spec,reg,'norm',np.linalg.norm(beta,axis=1))
        np.savez(suffix+'.npz',beta=beta,scheme=j)
if __name__=='__main__':select(list(corpus()))
