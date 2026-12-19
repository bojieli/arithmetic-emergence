from itertools import product
import numpy as np
from collections import Counter
def graph(d):
 V=list(product(range(5),repeat=3+(d==6)))
 I={v:i for i,v in enumerate(V)}
 def mul(u,v):
    return tuple((x+y+(u[0]*v[1] if k==2 else 0))%5 for k,(x,y) in enumerate(zip(u,v)))
 gens=[]
 for j in [0,1]+([3] if d==6 else []):
    for k in [1,4]:
        v=list(V[0]);v[j]=k;gens.append(tuple(v))
 left=np.array([[I[mul(h,p)] for h in gens] for p in V])
 return V,left,I,mul
def run(left,order,r,start=0):
 N,d=left.shape;L=order.shape[1]
 seen={};v=start;path=[];r=r.copy()
 while True:
    state=(v,r.tobytes())
    if state in seen:
        k=seen[state]
        return np.array(path[:k],int),np.array(path[k:],int)
    seen[state]=len(path)
    path.append(v)
    r[v]=(r[v]+1)%L
    v=left[v,order[v,r[v]]]
def metrics(path):
 nxt=np.roll(path,-1)
 return len(path),len(set(path)),len(set(zip(path,nxt)))
def checks(d):
 V,left,I,mul=graph(d)
 n=len(V)
 rng=np.random.default_rng(734+d)
 cases={}
 for k in range(3):
    a=[]
    for j in range(d if k==0 else (200 if d==4 else 40)):
        order=np.tile(np.arange(d),(n,1))
        if k==2:order=rng.permuted(order,axis=1)
        init=np.full(n,j,int) if k==0 else rng.integers(0,d,n)
        head,cycle=run(left,order,init)
        assert metrics(cycle)==(d*n,n,d*n)
        a.append(len(head))
    print('d',d,'kind',k,'trials',len(a),'head min mean median max',min(a),np.mean(a),np.median(a),max(a))
    cases[k]=(order,init,head,cycle)
 # deliberately repeat one edge everywhere or repeat an edge depending on the site
 q=np.tile(np.arange(d),(n,1))
 for name,extra in [('homogeneous',np.zeros(n,int))]:
    if name=='one':extra[0]=1
    order=np.column_stack([q,extra]);head,cycle=run(left,order,np.zeros(n,int))
    print(name,'head',len(head),'period',metrics(cycle),'count',Counter(np.bincount(cycle,minlength=n)))
 return cases
if __name__=='__main__':
 checks(4)
 checks(6)
