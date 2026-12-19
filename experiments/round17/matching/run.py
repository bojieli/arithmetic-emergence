from decimal import Decimal as D,getcontext
from pathlib import Path
import json, math
getcontext().prec=48
pi=D("3.141592653589793238462643383279502884197169399375")
def cosine(x):
    x=x%(2*pi)
    if x>pi:x-=2*pi
    a=b=D(1)
    for j in range(1,40):
        a*=-x*x/(2*j*(2*j-1));b+=a
    return b
def solve(n,fraction):
    U=D(8*n);B=2*pi*fraction
    length={4:50,8:34,16:26,32:24,64:22,128:20}[n]
    c=[2*cosine(B*j/2) for j in range(length+1)]
    # first return decomposition. kill any intermediate hits at the origin
    root=(0,0,0); state={root:D(1)}
    coeff=[]
    for k in range(1,length+1):
        nex={}
        for (x,y,w),amp in state.items():
            for v,a in (((x+1,y,w),c[y]),((abs(x-1),y,w),c[y]),((x,y+1,w),c[x]),((x,abs(y-1),w),c[x]),((x,y,w+1),2),((x,y,abs(w-1)),2)):
                if sum(v)>length-k:continue
                v=(min(v[:2]),max(v[:2]),v[2])
                nex[v]=nex.get(v,0)+a*amp
        if k%2==0:coeff.append(nex.pop(root,D(0)))
        state=nex
    assert coeff[0]==24
    s=U
    for _ in range(60):
        a=sum(v/s**(2*j+1) for j,v in enumerate(coeff))
        if abs(s-U-a)<D('1e-39'):break
        s=U+a
    assert abs(s-U-a)<D('1e-35')
    # tail via coupling norm squared 24 and norm of off-site hopping <=12
    eps=24/U*(12/U)**length/(1-12/U)
    return a,eps
out=[]
for n in [4,8,16,32,64,128]:
    a0,ep=solve(n,D(0))
    for tag,f in [('fixed_label',1/D(12*n*n)),('fixed_phase',1/D(12)),('dyadic',1/D(3))]:
        a,e=solve(n,f)
        split=(a0-a)*4*n**3
        error=(ep+e)*4*n**3
        ref=1-cosine(2*pi*f)
        assert split>error
        bound=8*(8*n)*(2*pi*f)**2*n*n/(8*n-12)**2
        assert split<bound
        out.append(dict(n=n,case=tag,delta=float(split),tail=float(error),expected=float(ref),ratio=float(split/ref),bound=float(bound)))
        print(n,tag,float(split),float(split/ref),float(error))
# Cone of allowed asymptotic phases. Integer test modulo d includes either orientation.
candidates={r:[(j,d) for d in range(1,101) for j in range(d) if math.gcd(j,d)==1 and all(((q*q-1)*j)%d==0 or ((q*q+1)*j)%d==0 for q in r)] for r in [(2,),(2,3),(2,3,5)]}
assert candidates[(2,3,5)]==[(0,1)]
assert (1,5) in candidates[(2,3)]
def matches(n,q,numerator,denominator):
    P=12*n*n
    return ((P*q*q*numerator//denominator)-(P*numerator//denominator))%P==0
for n in (1,2,4,8,16,32,64):
    assert matches(n,2,1,3) and not matches(n,3,1,3)
    assert not matches(n,2,1,12)
Path("results.json").write_text(json.dumps(dict(rows=out,phase_controls={str(k):v for k,v in candidates.items()}),indent=2)+"\n")
