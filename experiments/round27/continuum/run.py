from math import pi,sqrt
import itertools,json
from pathlib import Path
O=sqrt(1.2)
def nu(D):return sqrt(D*(D-.2)/(D+2.3+sqrt(5.29+4.8*D)))
def root(f,lo,hi):
    x=f(lo)
    assert x*f(hi)<=0
    for _ in range(50):
        mid=(lo+hi)/2
        if x*f(mid)>0:lo=mid
        else:hi=mid
    return (lo+hi)/2
def case(a,b,c,m,h):
    d=lambda r,j:(r*h)**2+j*j
    f=lambda r,j:nu(d(r,j))
    q=root(lambda t:f(a,t)+f(b,t)-f(a+b,0),0.,16.)
    return q,f(a+b,0)+f(c,m*q)-f(a+b+c,m*q)
def model(a,b,c,m,h):
    q,delta=case(a,b,c,m,h)
    labels=[(a,1),(b,-1),(c,m),(a+b,0),(a+c,m+1),(b+c,m-1),(a+b+c,m)]
    D=[(r*h)**2+(j*q)**2 for r,j in labels]
    W=list(map(nu,D));V=[.1/(d-w*w+2*O*w-.1) for d,w in zip(D,W)]
    def rate(i,j,k):
        A,B,C=V[i],V[j],V[k]
        return .1*(1+A+B-A*B+C*(A*B+A+B-1))/(2*(W[k]+O+(W[k]-O)*C*C))
    g1,g2=rate(0,1,3),rate(3,2,6)
    diffs=[W[i]+W[j]-W[k] for i,j,k in [(0,1,3),(3,2,6),(0,2,4),(1,2,5)]]
    return dict(abc=[a,b,c],m=m,h=h,q=q,Lz=2*pi/h,Lx=2*pi/q,g1=g1,g2=g2,quadratic=g1*g2/2,margin=min(h,q)**2-.2,detuning=diffs,D=D,W=W,V=V,labels=labels)
def scan():
    rows=[]
    for a,b,c in itertools.permutations(range(1,7),3):
        if a>b or a+b==c:continue
        for m in range(1,6):
            f=lambda h:case(a,b,c,m,h)[1]
            x=.46
            for y in [.5,.6,.8,1.,1.25,1.5,2.]:
                if f(x)*f(y)<0:
                    h=root(f,x,y)
                    rows.append(model(a,b,c,m,h))
                x=y
    return sorted(rows,key=lambda r:-r['quadratic'])
import tempfile,subprocess,math
from fractions import Fraction as F
def certify():
    # Rational one-sided sqrt enclosures for the selected model.
    scale=10**26
    def bounds(x):
        j=math.isqrt((x.numerator*scale*scale)//x.denominator)
        return F(j,scale),F(j+1,scale)
    def W(D):
        s,t=bounds(F(529,100)+F(24,5)*D)
        return bounds(D+F(23,10)-t)[0],bounds(D+F(23,10)-s)[1]
    def diff(a,b,c):return a[0]+b[0]-c[1],a[1]+b[1]-c[0]
    data=[]
    for index,H in enumerate(['.62958823','.62958824']):
        h=F(H)
        def f(i,j,q):return W((i*h)**2+(j*q)**2)
        lo,hi=F('.85'),F('.88')
        def first(q):return diff(f(1,1,q),f(3,-1,q),f(4,0,q))
        for _ in range(52):
            m=(lo+hi)/2
            l,u=first(m)
            if u<0:lo=m
            else:
                assert l>0
                hi=m
        assert first(lo)[1]<0<first(hi)[0]
        x=diff(f(4,0,lo),f(2,3,lo),f(6,3,hi))[0]
        y=diff(f(4,0,hi),f(2,3,hi),f(6,3,lo))[1]
        assert (x>0 if index else y<0)
        data.append(dict(h=H,q=[str(lo),str(hi)],second=[float(x),float(y)]))
    # Uniform sign of the first constraint by independent monotone bounds.
    u,v=F('.62958823'),F('.62958824')
    def Z(r,m,h,q):return W((r*h)**2+(m*q)**2)
    assert diff(Z(1,1,v,F('.85')),Z(3,-1,v,F('.85')),Z(4,0,u,0))[1]<0
    assert diff(Z(1,1,u,F('.88')),Z(3,-1,u,F('.88')),Z(4,0,v,0))[0]>0
    return data
def main():
    rootpath=Path(__file__).resolve().parent
    rows=scan()
    top=rows[0]
    assert top['abc']==[1,3,2] and top['m']==3
    h,q=top['h'],top['q']
    test=[(32,32,.03,0,1),(32,32,.03,1,1),(32,64,.03,0,1),(64,32,.03,0,1),
          (32,32,.03,0,1.01),(32,32,.005,0,1),(32,32,.005,1,1)]
    output=[]
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'test'
        subprocess.run(['c++','-std=c++17','-O3','-ffast-math',str(rootpath/'spectral.cpp'),'-o',exe],check=True)
        for N,dt,e,b,factor in test:
            cfg=[N,dt,q*factor,h,e,b,1280]
            buf=subprocess.check_output([exe],input=' '.join(map(str,cfg))+'\n',text=True)
            arr=[list(map(float,line.split())) for line in buf.splitlines()]
            assert len(arr)==65
            de,dq=[max(abs(a[k]/arr[0][k]-1) for a in arr) for k in [3,4]]
            assert de<1e-5 and dq<1e-9
            output.append(dict(config=cfg,relative_energy=de,relative_charge=dq,trace=arr))
            print(cfg,de,dq,arr[32][1:3],arr[-1][1:3],max(x[5] for x in arr),flush=True)
    assert abs(output[0]['trace'][-1][2]-output[3]['trace'][-1][2])<1e-6
    result=dict(certified=certify(),candidates=rows,field=output)
    (rootpath/'results.json').write_text(json.dumps(result,indent=1)+'\n')
if __name__=='__main__':main()
