"""Second-order graph wave: gap-mode clock test, no numerical dependencies."""
from math import sqrt,sin,cos,asin,tau,atan2,pi
from pathlib import Path
import json,cmath

def tridiagonal(p,r,even):
    assert p%2==0 and p>=6
    ids=range(p//2+1) if even else range(1,p//2)
    D=[4-2*cos(tau*((r*i)%p)/p) for i in ids]
    # Squared off-diagonal elements in reflection basis.
    B=[1.]*(len(D)-1)
    if even:B[0]=B[-1]=2.
    return D,B

def eigvals(p,r,even,all_eigen):
    D,B=tridiagonal(p,r,even)
    def count(x):
        v=D[0]-x
        n=0
        for i,b in enumerate(B):
            if abs(v)<1e-100:v=-1e-100
            if v<0:n+=1
            v=D[i+1]-x-b/v
        return n+(v<=0)
    out=[]
    for j in range(len(D) if all_eigen else 1):
        a=-.01;b=8.01
        for _ in range(62):
            mid=(a+b)/2
            if count(mid)<=j:a=mid
            else:b=mid
        out.append((a+b)/2)
    return out

def band(p,r):
    roots=sorted(eigvals(p,r,True,True)+eigvals(p,r,False,True))
    if r==0:roots[0]=0.
    tr=[4-2*cos(tau*r*i/p) for i in range(p)]
    assert abs(sum(roots)-sum(tr))<1e-10
    assert abs(sum(x*x for x in roots)-sum(x*x for x in tr)-2*p)<1e-10
    return roots

def omega(L,q):
    return sqrt(L+4*sin(q/2)**2)
def clock(L,v):
    assert L>0
    g=1-v*v
    d=g*g-v*v*L
    if d<0:return None
    x=v*v*L/(g+sqrt(d))
    q=2*asin(sqrt(x/2))
    w=omega(L,q)
    assert abs(sin(q)/w-v)<1e-11
    R=(w-q*v)/sqrt(L)
    return dict(v=v,q=q,rate=R,SR=sqrt(g),error=R-sqrt(g),leading_error=-L*v**4/(24*g**1.5))
def beat(L,v,delta):
    q=clock(L,v)['q']
    a,b=omega(L,q+delta),omega(L,q-delta)
    speed=(a-b)/(2*delta)
    # Track real signals via the complex quadrature of a conjugate pair.
    dt=.2
    def amplitude(t):
        return sum(cmath.exp(1j*(Q*speed*t-omega(L,Q)*t)) for Q in (q+delta,q-delta))
    phase=-sum(cmath.phase(amplitude((i+1)*dt)/amplitude(i*dt)) for i in range(100))
    return dict(delta=delta,speed=speed,rate=phase/(20*sqrt(L)))
out=[]
for r in range(12):
    roots=band(12,r)
    if r==0:assert max(abs(a-b) for a,b in zip(roots,sorted(4*sin(pi*i/12)**2 for i in range(12))))<1e-12
    for j,L in enumerate(roots):
        if L==0:continue
        out.append(dict(r=r,band=j,lam=L,vmax=(sqrt(L+4)-sqrt(L))/2,clocks=[clock(L,v) for v in (.3,.6,.8)],
                        beat=[beat(L,.3,dq) for dq in (.02,.002)]))
assert len(out)==143
for i,v in enumerate((.3,.6,.8)):
    valid=[e['clocks'][i]['rate'] for e in out if e['clocks'][i] is not None]
    print(v,len(valid),min(valid,default=None),max(valid,default=None),sqrt(1-v*v))
for j in (0,1):
    print('beat',max(abs(e['beat'][j]['rate']-e['clocks'][0]['rate']) for e in out),max(abs(e['beat'][j]['speed']-.3) for e in out))
print('bottom',[ (e['r'],e['lam'],e['vmax'],[c and c['rate'] for c in e['clocks']]) for e in out if e['band']==0 and e['r']<=6])
seq=[]
for level in range(6):
    p=12*4**level
    h=1/(2**level)
    vals=[]
    for r in range(1,7):
        L=eigvals(p,r,True,False)[0]
        vals.append(dict(r=r,lam=L,mass=sqrt(L)/h,continuum_estimate=sqrt(tau*r/12),clocks=[clock(L,v) for v in (.3,.6,.8)]))
    fixedL=next(e['lam'] for e in out if e['r']==1 and e['band']==0)
    highL=eigvals(p,p//2,True,False)[0]
    assert abs(highL-(4-2*sqrt(2)))<1e-12
    seq.append(dict(h=h,p=p,lowest=vals,fixed_p_mass=sqrt(fixedL)/h,fixed_p_clock=clock(fixedL,.6),high_r_lam=highL,high_r_clock=clock(highL,.3)))
    print(level,p,[(e['r'],round(e['mass'],7),e['clocks'][2] and round(e['clocks'][2]['rate'],8)) for e in vals if e['r'] in (1,6)])
for j in range(3):
    print('end',max(abs(e['clocks'][j]['error']) for e in seq[-1]['lowest']))
assert all(abs(e['beat'][1]['rate']-e['clocks'][0]['rate'])<8e-6 for e in out)
assert all(abs(e['mass']/e['continuum_estimate']-1)<.0002 for e in seq[-1]['lowest'])
assert all(abs(e['clocks'][2]['error'])<.00025 for e in seq[-1]['lowest'])
Path(__file__).with_name('results.json').write_text(json.dumps(dict(unit=out,refined=seq),indent=2)+'\n')
