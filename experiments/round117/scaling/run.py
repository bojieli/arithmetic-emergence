from math import log,cos,sin,pi,sqrt,acos
from pathlib import Path
import json,tempfile,subprocess
root=Path(__file__).resolve().parent
K=.20890894205034952
C=12*(1+K)
A=84.79318771573914
B=35.209983648649875
U=[A,B,-B,-A]
fp=lambda u:-.8+.2*log(abs(u))
r=1+.04*fp(A)
e=[2/(1+r),2*r/(1+r)]
e+=e[::-1]
mean=lambda a:sum(a)/len(a)
Z=1/mean([1/(e[i]*e[i-1]) for i in range(4)])
E2=mean([u*u for u in e])
E3=mean([u**3 for u in e])
a,b=C-fp(A)-25,C-fp(B)-75
f,g=.1*e[0]**2/A,.1*e[1]**2/B
x,y=(b*f-25*g)/(a*b-625),(a*g-25*f)/(a*b-625)
d=[x,y,-y,-x]
G=mean([t**4/(30*u*u)-.2*t*t*s/u for t,s,u in zip(e,d,U)])
D=C*mean([a*b*b for a,b in zip(e,d)])
def cell(r):
    a=[1.]*5
    for _ in range(400):
        b=[a[(j+1)%5]+a[(j-1)%5]+(4+2*cos(2*pi*r*j/5))*a[j] for j in range(5)]
        a=[v/b[0] for v in b]
    return a,K*(2-a[1]-a[-1])
if __name__=='__main__':print(Z,E2,E3,G,D,d,cell(1))
def field(kind):
    a,l=cell(1)
    b,m=cell(2)
    def point(i,j):
        v=a[i]*cos(2*pi*j/5)
        w=b[i]*cos(4*pi*j/5)
        return [20,v,10*v,10*(v+w),-10*(v+w)][kind]
    return [point(i,j) for i in range(5) for j in range(5)]
def micro():
    rows=[]
    for kind in range(5):
        for n in (1,2,4,8,16,32,64,128,256):
            for g in ((0,) if kind in (0,4) else (-.001,0,.001)):
                rows.append([kind,1/n,g,32*n,x,e[0],*field(kind)*2])
    data=''.join(' '.join(map(str,t))+'\n' for t in rows)
    with tempfile.TemporaryDirectory() as folder:
        exe=folder+'/micro'
        subprocess.run(['c++','-std=c++17','-O3',str(root/'micro.cpp'),'-o',exe],check=True)
        with (root/'raw.txt').open('w') as out:
            subprocess.run([exe],input=data,text=True,stdout=out,check=True)
if __name__=='__main__':micro()
def slow():
    rows=[[kind,g,n,*field(kind)] for kind in range(5) for g in (-.0001,0,.0001) for n in (2048,4096)]
    data=''.join(' '.join(map(str,t))+'\n' for t in rows)
    with tempfile.TemporaryDirectory() as folder:
        exe=folder+'/slow'
        subprocess.run(['c++','-std=c++17','-O3',str(root/'slow.cpp'),'-o',exe],check=True)
        return [list(map(float,t.split())) for t in subprocess.check_output([exe],input=data,text=True).splitlines()]
def static(eps):
    # Trial lift at four ticks, direct edge projection vs leading action.
    phi=field(2)
    var=lambda p,i:p[i]-mean(p[i//5*5:i//5*5+5])
    def pair(i):
        x,z=divmod(i,5)
        return [((x+t)%5)*5+z for t in (-1,1)]+[x*5+(z+t*x)%5 for t in (-1,1)]
    def bond(v):return mean([.5*K*sum((v[j]-v[i])**2 for j in pair(i)) for i in range(25)])
    low=[var(phi,i) for i in range(25)]
    high=[var([u*u for u in phi],i) for i in range(25)]
    l=E3*bond(low)
    q=D*mean([u*u for u in high])
    y=0
    for t,h0 in zip(e,d):
        for s in (-1,1):
            f=[eps*t*u+eps**2*s*h0*v for u,v in zip(low,high)]
            rev=[eps*t*u-eps**2*s*h0*v for u,v in zip(low,high)]
            z=mean([.5*K*eps**2*sum((rev[j]-f[i])**2 for j in pair(i))+
                      (.5*(6*(1+K)-4*K*eps**2))*(rev[i]-f[i])**2 for i in range(25)])
            y+=z*t/8/eps**4
    return dict(eps=eps,low=l,high=q,exact=y,error=y-l-q)
def score():
    tiny=[list(map(float,line.split())) for line in (root/'raw.txt').read_text().splitlines()]
    macro=slow();out=[]
    for kind in range(5):
        a,b,c=[t for t in macro if t[0]==kind and t[2]==4096]
        ref=dict(neutral=b[3],proj=b[4],source=(c[3]-a[3])*5)
        print(kind,ref)
        seq=[]
        for n in (1,2,4,8,16,32,64,128,256):
            u=[t for t in tiny if t[0]==kind and t[1]==1/n]
            p=next(t for t in u if t[2]==0)
            val=dict(eps=1/n,neutral=p[4],proj=p[5],mean_error=p[4]-b[3])
            if len(u)==3:
                l,m,r=u
                val.update(signed=(r[4]-l[4])/2,charged=(r[5]+l[5])/2-m[5],
                      source_scaled=n*(r[4]-l[4])/2,back_scaled=n*n*((r[5]+l[5])/2-m[5]))
            seq.append(val)
        out.append(dict(kind=kind,reference=ref,sequence=seq))
    obj=dict(C=C,Z=Z,E2=E2,E3=E3,G=G,D=D,d=d,macro=macro,
              static=[static(1/n) for n in (1,2,4,8,16,32,64,128,256)],runs=out)
    print(obj['static'][-1])
    (root/'results.json').write_text(json.dumps(obj,indent=2)+'\n')
if __name__=='__main__':score()
def probe(n):
    eps=1/n
    l=eps**2*cell(1)[1]
    a,b,c,d0=1,0,0,1
    p,q,r,s=0,0,0,0
    for u,t in zip(U,e):
        h=2+.04*(fp(u)-l)
        k=.08*l*t
        p,q,r,s=h*p-r+k*a,h*q-s+k*b,p,q
        a,b,c,d0=h*a-c,h*b-d0,a,b
    theta=acos((a+d0)/2)
    return dict(eps=eps,omega=theta*n/.8,sensitivity=.001*eps*(p+s)/(2*theta*sin(theta)))
def cubic(h):
    z=0.
    from math import log1p
    for u,t,v in zip(U,e,d):
        for s in (-1,1):
            a=h*t+s*h*h*v
            z+=.2*t*((s*u+a)*log1p(a/(s*u))-a)/8
    return dict(h=h,estimate=-z/h**3)
if __name__=='__main__':
    p=root/'results.json'
    s=json.loads(p.read_text())
    s.update(probes=[probe(2**j) for j in range(9)],quartic=[cubic(2**-j) for j in range(8)])
    print(s['probes'][-1],s['quartic'][-1])
    p.write_text(json.dumps(s,indent=2)+'\n')
