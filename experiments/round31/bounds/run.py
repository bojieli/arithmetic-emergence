"""Synthetic polarization tests, fixed sky and frequency, complex matched amplitudes."""
import math as m,random,json
from pathlib import Path
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def unit(a):
    z=m.sqrt(dot(a,a))
    return tuple(x/z for x in a)
def cross(a,b):return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))
def add(a,b,c=1):return [x+c*y for x,y in zip(a,b)]
def scale(a,c):return [x*c for x in a]
def inner(a,b):return dot([x.conjugate() for x in a],b)
def norm2(a):return inner(a,a).real
def project(a,b):return add(a,b,-inner(b,a)/norm2(b))
def length(a):return m.sqrt(norm2(a))
def normalize(a):return scale(a,1/length(a))
def smin(a,b):
    aa,bb=norm2(a),norm2(b);c=abs(inner(a,b))
    return m.sqrt(max(0,(aa+bb-m.hypot(aa-bb,2*c))/2))
def chi(d,p):
    def sf(t):
        y=t*t/2
        return m.exp(-y)*sum(y**j/m.factorial(j) for j in range(d//2))
    lo,hi=0.,20.
    for _ in range(80):
        k=(lo+hi)/2
        if sf(k)>p:lo=k
        else:hi=k
    return hi
x,y,z=(1,0,0),(0,1,0),(0,0,1)
def rotate(a,b):return unit(add(a,b)),unit(add(a,b,-1))
network=[(x,y),rotate(x,y),(x,z),rotate(x,z),rotate(y,z)]
k=unit((2,3,6));p=unit(cross(k,z));q=cross(k,p)
def response(a,b):return [.5*(dot(u,a)*dot(u,b)-dot(v,a)*dot(v,b)) for u,v in network]
P=add(response(p,p),response(q,q),-1)
X=scale(response(p,q),2)
S=response(k,k)
assert abs(dot(p,q))+abs(dot(p,k))+abs(dot(q,k))<1.e-14
assert length(add(add(response(p,p),response(q,q)),S))<1.e-14
U,V=normalize(P),normalize(project(X,P))
W=normalize(S)
overlap=m.hypot(dot(U,W),dot(V,W))
threshold=chi(4,.01)
tiso=chi(16,.01)
tt=chi(12,.01)
t1,t2=chi(4,.005),chi(20,.005)
def experiment(kind,snr,eps,N=4000):
    rng=random.Random(82345)
    pair={
        'isotropic':[W,W],
        'one_pattern':[U,scale(U,1j)],
        'elliptical':[normalize(add(P,X,1j)),normalize(add(P,X,1j))],
        'two_patterns':[U,V],
        'nearly_parallel':[U,normalize(add(U,V,.2))],
    }[kind]
    a,b=(scale(h,snr) for h in pair)
    counts=[0]*4
    for _ in range(N):
        c,d=(add(h,[complex(rng.gauss(0,1),rng.gauss(0,1)) for _ in h]) for h in (a,b))
        iso=m.sqrt(sum(norm2(project(h,W)) for h in (c,d)))
        ten=m.sqrt(sum(norm2(project(project(h,U),V)) for h in (c,d)))
        sv=smin([inner(U,c),inner(V,c)],[inner(U,d),inner(V,d)])
        robust=t1+eps/(1-eps)*(m.sqrt(norm2(c)+norm2(d))+t2)
        for i,flag in enumerate((iso>tiso,ten>tt,sv>threshold,sv>robust)):
            counts[i]+=int(flag)
    return dict(kind=kind,snr=snr,trials=N,eps=eps,second=smin(a,b),iso=counts[0],tensor=counts[1],rank=counts[2],robust=counts[3])
if __name__=='__main__':
    print(k,p,q,P,X,S,overlap,threshold,t1,t2)
    rows=[]
    for kind in ('isotropic','one_pattern','elliptical','two_patterns','nearly_parallel'):
        for snr in (3,5,8,12,24):
            t=experiment(kind,snr,.05)
            rows.append(t)
            if kind in ('two_patterns','nearly_parallel') or snr==12:print(t)
    # Frequency-dependent response with preferred axes. Multiplying the
    # reference scalar response by 1+(d/dt)^2 and adding terms proportional
    # to -(d/dt)^2 P and -(d/dt)^3 X leaves static metric data unchanged.
    def transfer(s):
        d=1j*s
        return add(add(scale(S,1+d*d),P,-d*d),X,-d**3)
    assert length(add(transfer(0),S,-1))<1e-12
    assert length(add(transfer(1),add(P,X,1j),-1))<1.e-12
    assert smin(transfer(.75),transfer(1))>.1
    assert smin(transfer(1),scale(transfer(1),2j))<1.e-7
    assert rows[17]['robust']==3980 and rows[22]['robust']==1
    assert smin(P,X)>.2
    assert smin(P,scale(P,1j))<1e-7
    assert rows[18]['rank']>3900
    assert rows[3]['iso']<100 and rows[3]['rank']<60
    Path(__file__).with_name('results.json').write_text(json.dumps(dict(
      direction=k,basis=[p,q],detectors=network,plus=P,cross=X,scalar=S,
      mixed_frequency_smin=smin(transfer(.75),transfer(1)),projection_of_unit_scalar_on_TT=overlap,thresholds=[tiso,tt,threshold,t1,t2],runs=rows),indent=2)+chr(10))
