from collections import Counter,defaultdict
from itertools import product,combinations_with_replacement,combinations
import numpy as np
from flint import fmpz_mat
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round464/ambiguity'))
from rank import group
ball=[0,125,500,25,100,1,4]
edge=[0,1,125]
G=np.stack(list(group()))
def basis(kind):
    ts=combinations_with_replacement(ball,4)
    result={}
    for t in ts:
        if kind=='edge' and not (len(set(t))==1 or len(set(t))==2 and 0 in t):continue
        subset=G[:,t]
        orbit=set(tuple(sorted(v)) for v in subset[(subset==0).any(1)])
        result[min(orbit)]=sorted(orbit)
    return dict(sorted(result.items()))
def matrices(B):
    coeff=defaultdict(lambda:np.zeros(len(B),dtype=int))
    for col,orbit in enumerate(B.values()):
        for term in orbit:
            assert term[0]==0
            for d in range(4):
                for v in combinations(term[1:],d):
                    coeff[v][col]-=term.count(0)
    return coeff
def exact(B):
    coeff=matrices(B)
    print('basis',len(B),'terms per detector',sum(map(len,B.values())))
    for k in range(4):
        A=np.stack([a for t,a in coeff.items() if len(t)<=1 or len(set(t))<=k])
        C=fmpz_mat(A.tolist())
        Z,d=C.nullspace()
        print('k',k,'rows',len(A),'rank',C.rank(),'null',d)
        if k and d:
            for col in range(d):
                print('null',col,[(tuple(map(int,t)),int(Z[j,col])) for j,t in enumerate(B) if Z[j,col]])
if __name__=='__main__':
    for k in ['edge','ball']:exact(basis(k))
