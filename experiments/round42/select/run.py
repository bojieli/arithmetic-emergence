from math import sqrt,hypot,log,exp,pi,cos,sin,fsum,prod
from pathlib import Path
import json
def eig(B):
    n=len(B);M=[row[:] for row in B]
    U=[[float(i==j) for i in range(n)] for j in range(n)]
    for _ in range(35):
        peak=0
        for i in range(n):
            for j in range(i+1,n):
                z=M[i][j];peak=max(peak,abs(z))
                if abs(z)<1e-14:continue
                t=(M[j][j]-M[i][i])/(2*z)
                t=(1 if t>=0 else -1)/(abs(t)+hypot(1,t))
                c=1/hypot(1,t);s=t*c
                for k in range(n):
                    if k!=i and k!=j:
                        x,y=M[k][i],M[k][j]
                        M[i][k]=M[k][i]=c*x-s*y
                        M[j][k]=M[k][j]=s*x+c*y
                    x,y=U[i][k],U[j][k]
                    U[i][k],U[j][k]=c*x-s*y,s*x+c*y
                M[i][i]-=t*z;M[j][j]+=t*z
                M[i][j]=M[j][i]=0.
        if peak<1e-13:break
    assert peak<1e-13
    return sorted([(M[j][j],U[j]) for j in range(n)],reverse=True)
def shape(n,bond=False):
    v=[exp(-.05*min(abs(i-bond*.5),n-abs(i-bond*.5))**2) for i in range(n)]
    def normalize(v):
        c=sqrt(fsum(x*x for x in v))
        return [x/c for x in v]
    def update(x):
        return [2*t-x[(i+1)%n]-x[i-1]-.2*log(t)*t for i,t in enumerate(x)]
    def energy(x):return fsum(a*b for a,b in zip(x,update(x)))
    v=normalize(v)
    for it in range(50000):
        a=update(v)
        w=normalize([x-.2*y for x,y in zip(v,a)])
        w=[(x+w[bond-i])/2 for i,x in enumerate(w)]
        d=max(abs(x-y) for x,y in zip(v,w));v=w
        if d<3e-15:break
    j=energy(v)
    L=[[(2-.2*log(v[i])-j if i==k else -1 if (i-k)%n in (1,n-1) else 0) for i in range(n)] for k in range(n)]
    modes=list(reversed(eig(L)))
    assert abs(modes[0][0])<1e-12
    residual=max(abs(x-j*y) for x,y in zip(update(v),v))
    print(n,it,max(v),min(v),j,.1*log(n),modes[1][0]-.2,modes[2][0]-.2,residual)
    return dict(n=n,bond=bond,f=v,j=j,residual=residual,lam=[z[0] for z in modes],iters=it)
shapes=[shape(n,bond) for n in [10,13,14,15,16,20,25,30] for bond in [False,True]]
from itertools import product
def calc(d,n=20,p=5):
    factor=next(s for s in shapes if s['n']==n and s['bond'])
    f=factor['f'];j=factor['j']
    J=d*j+.1*log(p)
    # Lower bound on hidden shifted XY operator, before the tangent subtraction.
    s=2*sin(pi/p)
    hgap=s/(1+s)+2*(-.2*log(max(f))-j)
    gap=factor['lam'][1]-.2
    assert hgap>.2 and gap>1e-9
    uleft=0;uright=1
    for _ in range(64):
        x=(uleft+uright)/2
        if x*x*(1.1+J-.2*log(x))<1:uleft=x
        else:uright=x
    R=(uleft+uright)/2
    prev=cur=R
    trace=[]
    for i in range(129):
        trace.append(cur)
        nxt=2*cur-prev-.04*cur*(1+J-.2*log(abs(cur)))
        prev,cur=cur,nxt
    # Independent direct evaluation over the full physical base, unit residue lift
    # Every Y shift sees identical residues. Distinct axes enter as cyclic indices.
    worst=0;power=0;energy=0
    def val(a):return prod(f[i] for i in a)/sqrt(p)
    for idx in product(range(n),repeat=d):
        z=val(idx)
        Lz=sum(2*z-val(idx[:k]+((a+1)%n,)+idx[k+1:])-val(idx[:k]+((a-1)%n,)+idx[k+1:]) for k,a in enumerate(idx))
        power+=p*z*z
        energy+=.5*R*R*p*z*(Lz+z*(1.1-.2*log(R*z)))
        worst=max(worst,abs(Lz-.2*z*log(z)-J*z))
    assert abs(power-1)<1e-10 and abs(energy-.5)<1e-10 and worst<1e-12
    out=dict(d=d,J=J,uniform=.1*log(p*n**d),hidden_lower=hgap-.2,tangent_gap=gap,R=R,energy=energy,power=power,res=worst,
             eff_sites=p/fsum(x**4 for x in f)**d,trace=trace)
    print(d,J,hgap-.2,gap,R,energy,worst,out['eff_sites'],max(map(abs,trace)))
    return out
runs=[calc(d) for d in (2,3,4)]
uniform=[]
for n in [10,13,14,15,20,30,40]:
    lam=4*sin(pi/n)**2
    uniform.append(dict(n=n,gap=lam-.2,unstable_axis_modes={d:2*d if lam<.2 else 0 for d in (2,3,4)}))
gain=1.004+sqrt(1.004**2-1)
z0=exp(5)
eps=1e-7
prev=z0*(1+eps/gain);cur=z0*(1+eps)
for _ in range(60):prev,cur=cur,2*cur-prev-.04*cur*(1-.2*log(cur))
print('gain',gain,gain**60,(cur/z0-1)/eps)
assert abs((cur/z0-1)/eps/gain**60-1)<1e-4
def perturb(row,lam):
    prev=cur=row['R']
    a,b,c,d=1.,0.,0.,1.
    samples=[]
    for it in range(1,2049):
        s=1+row['J']-.2*log(abs(cur))
        coef=2-.04*(s+lam-.2)
        a,b,c,d=coef*a-c,coef*b-d,a,b
        prev,cur=cur,2*cur-prev-.04*cur*s
        if it in [128,512,2048]:
            F=a*a+b*b+c*c+d*d
            samples.append(dict(n=it,singular=sqrt((F+sqrt(max(0,F*F-4)))/2),det=a*d-b*c))
    return dict(d=row['d'],lam=lam,samples=samples)
lams=next(s['lam'] for s in shapes if s['n']==20 and s['bond'])
transients=[perturb(row,l) for row in runs for l in [0,lams[1],lams[2],lams[3],lams[1]*2]]
for t in transients:print('mode',t['d'],t['lam'],[s['singular'] for s in t['samples']])
Path(__file__).with_name('results.json').write_text(json.dumps(dict(transients=transients,shapes=shapes,runs=runs,uniform=uniform,gain=gain,exact=gain**60,sim=(cur/z0-1)/eps),indent=2)+'\n')
