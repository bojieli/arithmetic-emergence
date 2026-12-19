# H1 check C5, non-exhaustive part: look for a rule f beating the linear rule by local search (floating point),
# then certify the comparison exactly with the integer tests of h1_prime.py.
# A found+certified f is a rigorous counterexample; not finding one proves nothing.
# usage: python3 h1_counter.py n [max number of block swaps, <=4]
import sys, numpy as np, time
import h1_prime as hp
from fractions import Fraction as F
n=hp.n;r=hp.r
restarts=int(sys.argv[2]) if len(sys.argv)>2 else 40
x=np.arange(n)
K=np.arange(1,r+1)[:,None,None];J=np.arange(n)[None,:,None]
base=np.zeros((r,n,n,n))
base[:,:,x,(x+1)%n]-=1;base[:,:,x,(x-1)%n]-=1
def g(f):
    H=base.copy()
    H[:,:,x,x]+=4-2*np.cos(2*np.pi*(J+K*np.array(f)[None,None,:])/n)
    lam=np.linalg.eigvalsh(H)[...,0]/8
    return ((r/K[:,0,0])*np.sqrt(np.maximum(lam.min(1),0))).min()
lin=list(range(n));glin=g(lin)
rng=np.random.default_rng(n)
best=(glin,lin);t0=time.time()
# stage 1: structured family seen in the exhaustive n=15,17 optima: linear rule with up to `restarts` (<=4) disjoint
# swaps of adjacent length-2 blocks  [a,a+1] <-> [a+2,a+3]
import itertools
maxsw=min(restarts,4)
def swapped(pos):
    f=lin.copy()
    for a in pos:f[a:a+2],f[a+2:a+4]=f[a+2:a+4],f[a:a+2]
    return f
tried=0
for m in range(1,maxsw+1):
    for pos in itertools.combinations(range(1,n-3),m):
        if any(q-p<4 for p,q in zip(pos,pos[1:])):continue
        f=swapped(pos);gv=g(f);tried+=1
        if gv>best[0]+1e-12:best=(gv,f)
# stage 2: greedy single-site polish of the best
cur,f=best;improved=True
while improved:
    improved=False
    for i in rng.permutation(np.arange(1,n)):
        for v in rng.permutation(n):
            if v==f[i]:continue
            h=f.copy();h[i]=int(v);gv=g(h)
            if gv>cur+1e-13:f,cur,improved=h,gv,True
best=(cur,f)
gb,fb=best
if gb>glin+1e-9:
    gmid=F(int(((gb+glin)/2)*10**13),10**13)
    ok=hp.passes(fb,gmid) and hp.fails(lin,gmid)
    print(n,'glin=%.12f'%glin,'gbest=%.12f'%gb,'gain=%.3e'%(gb-glin),'exact_certified=%s at g=%s'%(ok,float(gmid)),fb,'sec=%.0f'%(time.time()-t0),flush=True)
else:
    print(n,'glin=%.12f'%glin,'no better rule found among %d block-swap rules (not a proof)'%tried,'sec=%.0f'%(time.time()-t0),flush=True)
