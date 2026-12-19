# H1 check C5: is the linear (multiplication) rule the unique maximizer of the common threshold g(f) for odd n?
# Same exact integer branch and bound as round406/lift/certify.py + the canonical-word cut of thirteen.py,
# rewritten so that the threshold is derived from the linear rule itself.
# usage: python3 h1_prime.py n [margin]
import sys, numpy as np, time
from fractions import Fraction as F
from math import factorial
n=int(sys.argv[1]); margin=float(sys.argv[2]) if len(sys.argv)>2 else 1e-9
r=n//2; D=10**15
def atan(x): return sum((-1)**i*F(1,(2*i+1)*x**(2*i+1)) for i in range(30))
pi=16*atan(5)-4*atan(239)
def cosine(i):
    a=2*pi*min(i,n-i)/n
    return sum((-1)**j*a**(2*j)/factorial(2*j) for j in range(31))   # alternating tail < pi^62/62! < 1e-50
c=[cosine(i) for i in range(n)]
def gfloat(f):
    # g(f) = min_{k,j} (r/k) sqrt(lambda_min) ; also return binding k
    best=(9,0)
    x=np.arange(n);f=np.array(f)
    for k in range(1,r+1):
        for j in range(n):
            H=np.zeros((n,n))
            H[x,x]=4-2*np.cos(2*np.pi*(j+k*f)/n)
            H[x,(x+1)%n]-=1;H[x,(x-1)%n]-=1
            lam=np.linalg.eigvalsh(H)[0]/8
            v=(r/k)*np.sqrt(max(lam,0))
            if v<best[0]:best=(v,k)
    return best
lin=list(range(n))
glin,kbind=gfloat(lin)
def tables(g):
    # integer diagonals of 8(M-(g k/r)^2) in units 1/D, floor rounding; true value within [ds, ds+1)
    return [[int(D*(4-2*c[(j+k*fv)%n]-8*(g*k/r)**2)) for k in range(r,0,-1) for j in range(n)] for fv in range(n)]
def path(values):
    p,q=0,1
    for a in values:p,q=q,q*a-D*D*p
    return q
def cycle(ds,f,a,side):
    d=[ds[b][a]+side for b in f]
    return path(d)-D*D*path(d[1:-1])-2*D**n
def passes(f,g):
    # certified: every block is positive definite even after lowering each diagonal by 2/D
    ds=tables(g)
    for a in range(r*n):
        d=[ds[b][a]-2 for b in f]
        if not all(path(d[:l])>0 for l in range(1,n)):return False
        if not cycle(ds,f,a,-2)>0:return False
    return True
def fails(f,g):
    # certified: some block is not positive definite even after raising each diagonal by 2/D
    ds=tables(g)
    for a in range(r*n):
        d=[ds[b][a]+2 for b in f]
        if any(path(d[:l])<0 for l in range(1,n)) or cycle(ds,f,a,2)<0:return True
    return False
def search(g):
    ds=tables(g);found=[];visits=0
    def go(f,p,q):
        nonlocal visits
        visits+=1
        for i,d in enumerate(ds):
            prefix=f+[i]
            word=[(b-a)%n for a,b in zip(prefix,prefix[1:])]
            if any(word[:len(word)-l]>[(sign*z)%n for z in word[l:]] for l in range(len(word)) for sign in (1,-1)):continue
            t=[]
            for v,y,z in zip(d,p,q):
                a=(v+2)*z-D*D*y
                if a<0:break
                t.append(a)
            if len(t)<r*n:continue
            if len(prefix)<n:go(prefix,q,t);continue
            if any(cycle(ds,prefix,a,2)<0 for a in range(n*r)):continue
            found.append(prefix)
    go([0],[1]*(n*r),[z+2 for z in ds[0]])
    return found,visits
if __name__=='__main__':
    t0=time.time()
    gthr=F(int((glin-margin)*10**12),10**12)
    assert passes(lin,gthr), 'linear rule must pass its own threshold'
    found,visits=search(gthr)
    out=[]
    for f in found:
        gv,kb=gfloat(f)
        out.append((gv,f))
    out.sort(reverse=True)
    islin=lambda f:f==lin or f==[(-i)%n for i in range(n)]
    others=[(gv,f) for gv,f in out if not islin(f)]
    verdict='LINEAR_UNIQUE' if not others and any(islin(f) for _,f in out) else 'OTHER_SURVIVORS'
    cert=''
    if others and others[0][0]>glin+1e-11:
        gmid=F(int(((others[0][0]+glin)/2)*10**13),10**13)
        cert=' exact: better passes %s, linear fails %s at g=%s'%(passes(others[0][1],gmid),fails(lin,gmid),float(gmid))
        verdict='COUNTEREXAMPLE'
    print(n,'glin=%.12f'%glin,'binding_k=%d'%kbind,'thr=%s'%float(gthr),'visits=%d'%visits,'survivors=%d'%len(out),verdict,cert,'sec=%.0f'%(time.time()-t0),flush=True)
    for gv,f in out[:6]:print('   g=%.12f'%gv,f,flush=True)
