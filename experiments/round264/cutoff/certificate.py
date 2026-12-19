"""All-positive three-wave resonance test, fixed physical wavevector norm 1."""
from interval import I,D
import math,model as m,json
from pathlib import Path
m.dim=3
K0=I('.20890894205034952')
C=12*(1+K0)
def beta(n):
    q=.2/(n*math.sqrt(3))
    a,b=q/2,.35
    for _ in range(60):
        k=.5*(a+b)
        if sum(m.eig(p,n,1)[0] for p in [q,m.pi-k,m.pi+k-q])>2*m.pi:a=k
        else:b=k
    return k
def drive(exact):
    f=I('.2')*I('84.79318771573914').ln()-I('.8')
    g=-f/(1+I('.04')*f) if exact else I('.2')*I('35.209983648649875').ln()-I('.8')
    return f,g,g,f
def half(z,exact):
    x,y,*_=drive(exact)
    u=2+I('.04')*(x-z)
    v=2+I('.04')*(y-z)
    return 1+((u*v)**2-(u+v)**2)/2,u*v-2
def cos(x):
    assert abs(x).h<2
    t=I(1);s=t
    for j in range(1,21):
        t=-t*x*x/((2*j-1)*(2*j))
        s+=t
    err=(I(2)**42/math.factorial(42)).h
    return s+I(err.copy_negate(),err)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[1]*b[0]+a[0]*b[1]
def mode(x,n,high,exact):
    K=K0/n**2;H=1+K0-K
    sign=-1 if high else 1
    L1=6*(1-sign*cos(x));L5=6*(1-sign*cos(5*x));L4=6*(1-cos(4*x))
    L=K*L1+H*L5
    D14=K*(I('.8')*L1+I('.2')*L4)
    filt=1-L/C
    rs=[2+I('.04')*(f-L) for f in drive(exact)]
    a,b,c,d=I(1),I(0),I(0),I(1)
    for r in rs:a,b,c,d=r*a-c,r*b-d,a,b
    co=(a+d)/2
    assert co.h<1 and co.l>-1 and b.h<0 and filt.l>0 and L.l>0 and D14.l>0
    si=(1-co**2).sqrt()
    z=((co-a)/b,-si/b)
    v=(I(1),I(0))
    out=[]
    for r in rs:
        out.append(v)
        z,v=v,(r*v[0]-z[0],r*v[1]-z[1])
    return (co,si),out,filt
def evaluate(n,k,exact):
    q=I('.2')/(n*I(3).sqrt())
    a,A,t=mode(q,n,False,exact)
    b,B,u=mode(k,n,True,exact)
    c,C,v=mode(k-q,n,True,exact)
    r=mul(a,b)
    assert r[1].h<0
    S=(I(0),I(0))
    for X,Y,Z in zip(A,B,C):S=add(S,mul(mul(X,Y),Z))
    return c[0]-r[0],S[0],S[1],t*u*v
def enc(v):return [str(v.l),str(v.h)]
def test(n,exact):
    z=D(str(beta(n)))
    k=I(z-D('1e-12'),z+D('1e-12'))
    a=evaluate(n,I(k.l),exact)[0];b=evaluate(n,I(k.h),exact)[0]
    _,re,im,t=evaluate(n,k,exact)
    assert (a*b).h<0 and abs(re).l>0 and abs(im).l>0
    return dict(n=n,exact=exact,beta=enc(k),left=enc(a),right=enc(b),re=enc(re),im=enc(im),filter=enc(t))
def upper(exact):
    m,s=half(C,exact)
    f,_=half((1+K0)/(32**2),exact)
    margin=f-(2*m*m-1)
    assert s.l>0 and m.l>-1 and m.h<0 and margin.l>0
    return dict(exact=exact,corner=enc(m),xy2=enc(s),softlower=enc(f),margin=enc(margin))
if __name__=='__main__':
    data=dict(bounds=[upper(x) for x in [True,False]],hits=[test(n,x) for n in range(1,32) for x in [True,False]])
    Path('certified.json').write_text(json.dumps(data,indent=2)+'\n')
    print('verified brackets',len(data['hits']),'minimum high-n exclusion margin',min(float(y['margin'][0]) for y in data['bounds']))
