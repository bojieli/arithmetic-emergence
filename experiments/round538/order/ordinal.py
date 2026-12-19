from pathlib import Path
import numpy as np
from long import score,tree
rng=np.random.default_rng(5385)
def rank(x):
    return np.argsort(np.argsort(x,axis=0),axis=0)
def record(x,perm,kind,times,noise):
    r=rank(x)
    y=[]
    for n in (625,25,5,3):
        votes=(r[:,rng.choice(625,n,replace=False)]==1).sum(axis=1)
        y.append([int(perm[votes.argmax()]==1 and (votes==votes.max()).sum()==1),int((votes==votes.max()).sum()!=1)])
    out.setdefault((kind,times,noise),[]).append(y)
out={}
# Retain the R535 shuffle and its noise stream, no force regression.
s=Path('../../round535/order/infer.py').read_text()
s=s[:s.index('     M,G=operators_batch')]+'     record(x,perm,kind,times,noise)\n'+s[s.index('rows=[]'):s.index("with open('orders.csv'")]
exec(s)
for key,v in out.items():print('triple',key,np.asarray(v).sum(axis=0).tolist())
for state in ['mixed','wave']:
 y=np.load(state+'_0.00625.npy',mmap_mode='r')
 rng=np.random.default_rng(5386)
 for multi in [1,10,40]:
    for sigma in (0,1e-5):
        result={n:[] for n in [625,25,5]}
        for _ in range(100):
            t=np.r_[0,np.cumsum(rng.integers(1,4,32))]*multi
            t+=rng.integers(len(y)-t[-1])
            perm=rng.permutation(len(t))
            x=y[t[perm]]+rng.normal(0,sigma,(len(t),625))
            for n in result:
                z=x[:,rng.choice(625,n,replace=False)]
                r=rank(z)
                result[n].append([score(*tree(z),perm)[0],score(*tree(r),perm)[0]])
        for n,a in result.items():
            print('long',state,multi,sigma,n,'metric/rank hits',*(np.array(a)=='correct').sum(axis=0))
