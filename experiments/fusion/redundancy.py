"""Exact odd-modulus cyclic Fourier positivity threshold, standard Python >=3.10."""
from pathlib import Path
from math import comb
import json
if not __debug__:raise RuntimeError('Use assertions')
def residues(q,r):
    p=[0]*q
    for k in range(r+1):p[k%q]+=comb(r,k)
    return p
def certificate(q,r,full=False):
    assert q>=3 and q%2 and r>=0
    p=residues(q,r)
    least=4**r+1
    total=0
    for d in range(q):
        pairs=[p[i]*p[(i+d)%q] for i in range(q)]
        # w_i+w_{i-1}=2M_i. Alternating inversion for odd cycle.
        w=sum((-1 if k%2 else 1)*pairs[-k] for k in range(q))
        start=w
        for i in range(q):
            if i:w=2*pairs[i]-w
            if full:assert w==sum((-1 if k%2 else 1)*pairs[(i-k)%q] for k in range(q))
            if w<least:least=w;idx=(i,(i+d)%q)
            total+=w
        assert w+start==2*pairs[0]
    assert total==4**r
    return least,idx
def threshold(q):
    lo,hi=0,q
    while certificate(q,hi)[0]<0:lo,hi=hi,2*hi
    while hi-lo>1:
        m=(lo+hi)//2
        if certificate(q,m)[0]<0:lo=m
        else:hi=m
    bad,x=certificate(q,lo,full=q<22)
    ok,y=certificate(q,hi,full=q<22)
    assert bad<0<=ok
    if q<32:
        assert all((certificate(q,r)[0]>=0)==(r>=hi) for r in range(hi+4))
    return dict(q=q,copies_per_side=hi,minimum_numerator_previous=bad,previous_coordinate=x,minimum_numerator=ok,coordinate=y)
def main():
    tests=[]
    for r in range(1,51):
        for d in range(-r,r+1):
            s=sum((-1)**k*comb(r,k)*comb(r,k+d) for k in range(r+1) if 0<=k+d<=r)
            assert abs(s)==(0 if (r+d)%2 else comb(r,(r+d)//2))
    for q in list(range(3,102,2))+[127,159,191,223,255,319,383,447,511]:
        tests.append(threshold(q))
    (Path(__file__).resolve().parent/'redundancy.json').write_text(json.dumps(tests,indent=2)+'\n')
    print([(r['q'],r['copies_per_side']) for r in tests])
if __name__=='__main__':main()
