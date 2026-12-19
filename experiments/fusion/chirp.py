"""Check support intersection rank by independent floating point elimination, and test exact constructions on grid."""
import math, cmath, itertools,json
from pathlib import Path
def rank(m):
    n=0
    for j in range(len(m[0])):
        if n>=len(m):break
        i=max(range(n,len(m)),key=lambda i:abs(m[i][j]))
        if abs(m[i][j])<1e-8:continue
        m[i],m[n]=m[n],m[i]
        f=m[n][j];m[n]=[v/f for v in m[n]]
        for k in range(n+1,len(m)):
            f=m[k][j]
            if abs(f)>1e-14:
                m[k]=[u-f*v for u,v in zip(m[k],m[n])]
        n+=1
    return n
def calc(q,r):
    w=cmath.exp(math.tau*1j/q)
    def z(i):return w**(i%q)
    ix=list(itertools.product(range(r+1),repeat=2))
    # direct evaluation B(a,b)-chirp*A(a,b)=0: no DFT factorization.
    m=[]
    for a,b in itertools.product(range(q),repeat=2):
        row=[z(a*i+b*j) for i,j in ix]
        m.append(row+[-z(a*b)*x for x in row])
    nullity=2*len(ix)-rank(m)
    assert nullity==max(0,2*(r+1)-q)**2,(q,r,nullity)
    return nullity
def witness(q):
    r=q//2
    z=lambda t:cmath.exp(1j*math.tau*(t%q)/q)
    a=[1]
    for k in range(r+1,q):
        a=[u-z(k)*v for u,v in zip([0]+a,a+[0])]
    a+=[0]*(r+1-len(a))
    g=[sum(x*z(k*i) for i,x in enumerate(a)) for k in range(q)]
    assert max([abs(v) for v in g[r+1:]] or [0])<1e-8
    v=[math.sqrt(math.comb(r,i)/2**r) for i in range(r+1)]
    ix=list(itertools.product(range(r+1),repeat=2))
    A=[a[i]*a[j]*z(i*j) for i,j in ix]
    B=[g[i]*g[j]*z(-i*j)/q for i,j in ix]
    # Frobenius normalization suffices for contraction
    weight=sum((abs(x)**2+abs(y)**2)/(v[i]*v[j])**2 for x,y,(i,j) in zip(A,B,ix))
    probs=[]
    for a,b in itertools.product(range(q),repeat=2):
        u=sum(x*z(a*i+b*j) for x,(i,j) in zip(A,ix))
        t=sum(x*z(a*i+b*j) for x,(i,j) in zip(B,ix))
        assert abs(t-z(a*b)*u)/math.sqrt(weight)<1e-10
        probs.append(2*abs(u)**2/weight)
    return dict(q=q,r=r,minimum=min(probs),mean=sum(probs)/len(probs),max=max(probs),zeros=sum(p<1e-14 for p in probs))
if __name__=='__main__':
    table={q:[calc(q,r) for r in range(q)] for q in range(2,11)}
    ans=dict(direct_nullities=table,witnesses=[witness(q) for q in range(3,19)])
    print(ans)
    Path(__file__).with_suffix('.json').write_text(json.dumps(ans,indent=2)+'\n')
