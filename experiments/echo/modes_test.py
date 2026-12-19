"""Klein relation over Z, Maxwell residuals via directional differences, temporal mismatch."""
from pathlib import Path
import random,math as m,cmath,json
def prod(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def power(a,n):
    p=[1]
    for _ in range(n):p=prod(p,a)
    return p
def form(d,coeff):return [coeff.get(i,0) for i in range(d+1)]
A=form(12,{11:1,6:11,1:-1})
H=form(20,{20:-1,15:228,10:-494,5:-228,0:-1})
K=form(30,{30:1,25:522,15:0,20:-10005,10:-10005,5:-522,0:1})
a,h,k=power(A,5),power(H,3),power(K,2)
assert all(x+y==1728*z for x,y,z in zip(k,h,a))
assert a[0]*h[5]!=h[0]*a[5]
def val(p,x):
    z,w=x
    return sum(c*z**i*w**(len(p)-1-i) for i,c in enumerate(p) if c)
def flow(x,i,t):
    z,w=x; u,v=[(-w.conjugate(),z.conjugate()),(1j*w.conjugate(),-1j*z.conjugate()),(1j*z,1j*w)][i]
    return z*m.cos(t)+u*m.sin(t),w*m.cos(t)+v*m.sin(t)
rng=random.Random(120)
points=[]
for _ in range(128):
    q=[rng.gauss(0,1) for j in range(4)]
    r=m.hypot(*q);points.append((complex(*q[:2])/r,complex(*q[2:])/r))
def residual(p,step):
    d=len(p)-1
    err=0
    for x in points:
        s=val(p,x)
        u,v,w=[(val(p,flow(x,i,step))-val(p,flow(x,i,-step)))/(2*step) for i in range(3)]
        # U=(1,-i,0). curl(sU)=-2sU+grad(s) cross U
        err=max(err,abs(u-1j*v),abs(1j*w+d*s))
    return err/((d+2)*max(abs(val(p,x)) for x in points))
out={}
for p in [A,H,K,prod(A,H),a,h,k]:
    t=[residual(p,r) for r in (1e-4,1e-5,1e-6)]
    assert t[-1]<2e-8
    out.setdefault(len(p)-1,[]).append(t)
def signal(j):
    t=2*m.pi*j/256
    v=lambda d:cmath.exp(1j*(2+d)*t)
    return v(12)+v(20),v(12)*v(20),v(12)*v(20)*v(0).conjugate()
lines=[]
for trace in zip(*(signal(j) for j in range(256))):
    lines.append([k for k in range(128) if abs(sum(z*cmath.exp(-2j*m.pi*k*j/256) for j,z in enumerate(trace))/256)>1e-9])
assert lines==[[14,22],[36],[34]]
print(out,lines)
Path('modes_test.json').write_text(json.dumps(dict(identity=True,residuals=out,frequency_lines=lines),indent=2)+'\n')
