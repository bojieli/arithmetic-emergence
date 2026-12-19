from theory import *
import itertools
pairs=list(itertools.combinations(range(4),2))
def prod(v):return math.prod(v)
def normalized(z):return math.remainder(z,2*m.pi)
def geom(d,P):
    if d==0:return complex(P)
    return cmath.exp(-.5j*d*(P-1))*math.sin(.5*P*d)/math.sin(.5*d)
class Decomposition:
 def __init__(self,n,q,k,g,exact=False):
    self.p=[q,q,k,-2*q-k]
    self.n=n
    delta,C,D,Y,W=compute(n,q,k,g)
    self.C=C;self.delta=0. if exact else delta
    self.alt=sum(W)
    self.terms=[]
    self.free={}
    self.corrections=Y
    self.amp=1.
    self.prepared=False
    def K(u,v):
        a,b,c=[m.symbols(x,n) for x in [u,v,u+v]]
        return g*a[2]*b[2]*c[2]*(a[0]+b[0]+c[0])
    M=[m.eig(x,n,1) for x in self.p]
    for i,j in pairs:
        l,h=[k for k in range(4) if k!=i and k!=j]
        u,v=self.p[l],self.p[h]
        t,z,X=m.eig(u+v,n,1)
        a,b,Y0=Y[l,h]
        d=(b-z.conjugate()*a)/(z-z.conjugate())
        self.free[l,h]=(M[l][0]+M[h][0],t,z,d,a-d)
        A=M[i][0]+M[j][0]
        w=-1j*n*n*A/8*K(self.p[i],self.p[j])
        for tau,r in [(1,d),(-1,a-d)]:
            x=X if tau==1 else [e.conjugate() for e in X]
            H=w*r*sum(x*y*z for x,y,z in zip(M[i][2],M[j][2],x))
            eta=normalized(A+tau*t)
            self.terms.append(((l,h),tau,eta,H))
 def corr(self,s,P):
    A,t,z,d,e=self.free[s]
    a,b,_=self.corrections[s]
    mu=cmath.exp(-1j*A*P)
    if self.prepared:return a*mu,b*mu
    u=d*cmath.exp(-1j*t*P)
    v=e*cmath.exp(1j*t*P)
    return a*mu-u-v,b*mu-z*u-z.conjugate()*v
 def initial(self,P):
    U=0.
    for j in (1,2,3):
        z,w=self.corr((0,j),P)
        l,h=[i for i in range(4) if i and i!=j]
        v,u=self.corr((l,h),P)
        r=self.p[0]+self.p[j]
        a,b,c,e=m.transfer(r,self.n,1);t=m.eig(r,self.n,1)[0]
        U+=.5*t/(8*(.2/self.n)**2*math.sin(t))*(2*c*z*v-2*b*w*u+(e-a)*(z*u+v*w))
    return U
 def predict(self,P):
    prepared=self.alt*geom(self.delta,P)
    transient=0 if self.prepared else sum(H*geom(eta,P) for p,t,eta,H in self.terms)
    return prepared-transient+self.initial(P)-self.initial(0)
 def errorbound(self):
    a=sum(abs(H)/abs(math.sin(eta/2)) for p,t,eta,H in self.terms)
    def mag(s):
        A,t,z,d,e=self.free[s]
        x,y,_=self.corrections[s]
        return abs(x)+abs(d)+abs(e),abs(y)+abs(z)*(abs(d)+abs(e))
    U=0.
    for j in (1,2,3):
        z,w=mag((0,j))
        l,h=[i for i in range(4) if i and i!=j]
        v,u=mag((l,h))
        r=self.p[0]+self.p[j]
        a,b,c,e=m.transfer(r,self.n,1);t=m.eig(r,self.n,1)[0]
        U+=.5*t/(8*(.2/self.n)**2*math.sin(t))*(2*abs(c)*z*v+2*abs(b)*w*u+abs(e-a)*(z*u+v*w))
    return a,U
