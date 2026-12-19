from itertools import product
from collections import Counter
from math import comb
import numpy as np

def group():
    x,y,z,w=np.indices((5,)*4).reshape(4,-1)
    for a,b,c in product([-1,1],repeat=3):
        for swap in (0,1):
            X,Y,Z=(y,x,x*y-z) if swap else (x,y,z)
            U,V,W,S=a*X,b*Y,a*b*Z,c*w
            for i,j,l,m in product(range(5),repeat=4):
                yield np.ravel_multi_index((U+i,V+j,W+l+i*V,S+m),(5,)*4,mode='wrap')
def cycles(G):
    counts=Counter()
    for p in G:
        ident=np.arange(len(p))
        f1=int(np.sum(p==ident))
        q=p[p]
        f2=int(np.sum(q==ident))
        f3=int(np.sum(p[q]==ident))
        f4=int(np.sum(q[q]==ident))
        counts[f1,(f2-f1)//2,(f3-f1)//3,(f4-f2)//4]+=1
    return counts

def dims(counts):
    c=Counter()
    n=sum(counts.values())
    for (a,b,d,e),m in counts.items():
        vals={'4':a,'31':a*(a-1),'22':comb(a,2)+b,
              '211':a*(comb(max(a-1,0),2)+b),
              '1111':comb(a,4)+comb(a,2)*b+comb(b,2)+a*d+e,
              '111':comb(a,3)+a*b+d}
        c.update({k:m*v for k,v in vals.items()})
    assert all(v%n==0 for v in c.values())
    v={k:r//n for k,r in c.items()}
    N=sum(v.values())-v['111']
    null=[N-v['4']-v['22'],v['211']+v['22']-v['31']+v['1111']-v['22'],v['1111']-v['111'],0]
    print('size',n,v,'total',N,'null',null,'rank',[N-z for z in null])
    return null

if __name__=='__main__':
    counts=cycles(group())
    print(counts)
    dims(counts)
