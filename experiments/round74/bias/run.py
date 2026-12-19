from math import sqrt,log,exp,acosh,pi,sin
from cmath import sqrt as csqrt
from pathlib import Path
import json
D=25.
def root(f,a,b):
    s=f(a)
    assert s*f(b)<=0
    for _ in range(53):
        c=(a+b)/2
        if f(c)*s>0:a=c
        else:b=c
    return (a+b)/2
def solve(M,v):
    a=[list(row)+[s] for row,s in zip(M,v)]
    for i in range(len(a)):
        j=max(range(i,len(a)),key=lambda j:abs(a[j][i]))
        a[i],a[j]=a[j],a[i]
        a[i]=[v/a[i][i] for v in a[i]]
        for j in range(len(a)):
            if i!=j:a[j]=[x-a[j][i]*y for x,y in zip(a[j],a[i])]
    return [row[-1] for row in a]
r=root(lambda r:D*(2+r-1/r)+.2*log(r),.414,.42)
v=D*r;w=D*(1/r-2)
C0=.5*(sqrt((v-w)**2+4*D*D)-v-w)-.2
A0=exp(5*(1+C0-D*(1-r)))
B0=r*A0
eta=(v+C0+.2)/D

def f(u):return u*(1-.2*log(abs(u)))
def deriv(u):return .8-.2*log(abs(u))
def matrix(C,z):
    A,B,x,y=z
    g,h=[.5*(deriv(s+t)+deriv(s-t)) for s,t in ((A,x),(B,y))]
    j,k=[.5*(deriv(s+t)-deriv(s-t)) for s,t in ((A,x),(B,y))]
    return [[C-D+g,D,j,0],[D,C-3*D+h,0,k],[j,0,g-D,D],[0,k,D,h-D]]
def residual(C,z):
    A,B,x,y=z
    g,h=[.5*(f(s+t)+f(s-t)) for s,t in ((A,x),(B,y))]
    j,k=[.5*(f(s+t)-f(s-t)) for s,t in ((A,x),(B,y))]
    return [D*(B-A)+C*A+g,D*(A-3*B)+C*B+h,D*(y-x)+j,D*(x-y)+k]

def reduced(K):
    return [K[0],K[1],[u-v for u,v in zip(K[2],K[3])],[0,0,1,0]]
def branch(C,x):
    z=[A0*exp(5*(C-C0)),B0*exp(5*(C-C0)),x,x*eta]
    for _ in range(8):
        g,h,j,k=residual(C,z)
        corr=solve(reduced(matrix(C,z)),[-g,-h,k-j,0])
        z=[u+v for u,v in zip(z,corr)]
        if max(map(abs,corr))<1e-12:break
    g,h,j,k=residual(C,z)
    assert max(abs(g),abs(h),abs(j-k))<1e-10
    K=matrix(C,z)
    q=solve(reduced(K),[0,0,0,1])
    slope=sum(v*w for v,w in zip(q,K[2]))
    return z,(j+k)/2,slope,q

def normal():
    K=matrix(C0,[A0,B0,0,0])
    p,q=solve([row[:2] for row in K[:2]],[.1/A0,.1*eta**2/B0])
    k=(1+eta*eta)/(1+eta)
    c=(-.2*(p/A0+q*eta**2/B0)+(.2/6)*(1/A0**2+eta**4/B0**2))/(1+eta)
    return dict(r=r,A=A0,B=B0,C=C0,kappa=(C0-12)/12,eta=eta,p=p,q=q,linear=k,cubic=c)
coef=normal()

def floquet(C,z,l):
    # Four-tick transfer followed by sign reversal of staggered variation.
    A,B,x,y=z
    a,b,c,d=[[float(i==j) for j in range(4)] for i in range(4)]
    for s,t in [(A,x),(B,y),(-B,y),(-A,x)]:
        g=.5*(deriv(s+t)+deriv(s-t))
        h=.5*(deriv(s+t)-deriv(s-t))
        a,b,c,d=([(2-(g+l)/D)*u-h*v/D-w for u,v,w in zip(a,b,c)],
                 [(2-(g+C-l)/D)*v-h*u/D-w for u,v,w in zip(a,b,d)],a,b)
    M=[a,[-x for x in b],c,[-x for x in d]]
    t=sum(M[i][i] for i in range(4))
    t2=sum(M[i][j]*M[j][i] for i in range(4) for j in range(4))
    disc=2*t2-t*t+8
    z1=(t+csqrt(disc))/2
    z2=(t-csqrt(disc))/2
    radius=max(abs((s+csqrt(s*s-4))/2) for s in (z1,z2,-z1,-z2))
    return dict(l=l,t=t,disc=disc,growth=log(radius)/.8,Q=[z1.real,z2.real])

def band(C,z):
    a,b=0.,.02
    fn=lambda l:floquet(C,z,l)['disc']
    for _ in range(60):
        u=(2*a+b)/3;v=(a+2*b)/3
        if fn(u)<fn(v):b=v
        else:a=u
    m=(a+b)/2
    return dict(low=root(fn,0,m),high=root(fn,m,.1),**floquet(C,z,m)) if fn(m)<0 and fn(0)>0 else floquet(C,z,m)

def fold(x):
    C=root(lambda C:branch(C,x)[2],C0-.0001,C0+.01)
    z,b,s,v=branch(C,x)
    q=sum(y*w for y,w in zip(v,z))
    norm=v[2]**2+v[3]**2-v[0]**2-v[1]**2
    counter=band(C,z)
    return dict(x=x,C=C,kappa=(C-12)/12,z=z,bias=b,slope=s,tangent=v,overlap=q/2,residue=q*q/(2*norm),
            dc2=(C-C0)/x**2,b3=b/x**3,collision=counter,zero=floquet(C,z,0))
def step(z,C,b,n):
    A,B,x,y=z
    s=A;t=x
    u=s;v=t
    lag={}
    for j in range(n):
        a=f(s+t);d=f(s-t)
        s,t,u,v=2*s-u-(C*s+.5*(a+d))/D,2*t-v+(b-.5*(a-d))/D,s,t
        if (j+1)%8==0:lag[(j+1)//8]=[s,t]
    return lag

def controls(row):
    C=row['C'];x=row['x'];z=row['z']
    v=row['tangent'];b=row['bias']
    mass=sum(i*j for i,j in zip(v,z))
    assert abs(mass-5*b*(v[2]+v[3]))<1e-11
    no_tune=branch(C0,x)
    no_bias_x=root(lambda t:branch(C,t)[1],1.2*x,2*x)
    recover=branch(C,no_bias_x)
    zero=branch(C,0)
    row['control']=dict(fixed_C_bias=no_tune[1],fixed_C_slope=no_tune[2],
        unbiased_x=no_bias_x,unbiased_slope=recover[2],unbiased_center=floquet(C,recover[0],0),
        symmetric_slope=zero[2],symmetric_center=floquet(C,zero[0],0),ward_error=mass-5*b*(v[2]+v[3]))
    dom=[]
    for N in (500,1600,1800,2000,6250):
        l=4*sin(5*pi/N)**2+4*row['kappa']*sin(pi/N)**2
        dom.append(dict(N=N,**floquet(C,z,l)))
    row['first_mode']=dom
    # Reciprocal detector response to a positive RHS source proportional to the field.
    pol=[]
    for l in (1e-4,1e-6,1e-8,1e-10):
        J=matrix(C,z)
        for i in range(4):J[i][i]+=l*(-1 if i<2 else 1)
        y=solve(J,z)
        pol.append(dict(l=l,scaled_chi=l*sum(a*b for a,b in zip(y,z))/2,
                        scaled_subtracted=l*sum(a*(b+5*a) for a,b in zip(z,y))/2))
    row['resolvent']=pol
    return row
def removal(row):
    b=row['bias'];z=row['z'];C=row['C']
    r=step(z,C,0,8*2048)
    control=step(z,C,b,8*2048)
    return dict(after=[dict(m=j,A=r[j][0],x=r[j][1],retained=control[j][1]) for j in (1,16,64,128,256,512,1024,2048)],
        max_held=max(abs(i[1]-z[2]) for i in control.values()),
        last_range=[f(i[1] for j,i in r.items() if j>1024) for f in (min,max)])
if __name__=='__main__':
    from certificate import certify
    entries=[controls(fold(x)) for x in (.05,.1,.2,.5,1.,2.)]
    result=dict(normal=coef,proof=certify(),folds=entries,removal=removal(entries[-2]))
    print(result['removal'])
    print(entries[-2])
    Path(__file__).with_name('results.json').write_text(json.dumps(result,indent=2)+'\n')
