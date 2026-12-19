import math,cmath
import model as m
from functools import lru_cache
m.dim=3
n=32
def geom(theta,P):
    theta=math.remainder(theta,math.tau)
    if abs(theta)<1.e-16:return P
    return math.sin(.5*theta*P)/math.sin(.5*theta)*cmath.exp(-.5j*(P-1)*theta)
class Rule:
    def __init__(self,N,q,low,on):
        self.N=N;self.q=q;self.low=low;self.step=math.tau/N;self.on=on
    def band(self,i):
        return (i+self.N//2)%self.N-self.N//2
    def theta(self,k):return self.eig(k)[0]
    def angle(self,k):return -self.theta(k) if abs(k) in self.low else self.theta(k)
    @lru_cache(None)
    def eig(self,k):
        x,p,U=m.eig(abs(k)*self.step,n,self.on)
        return (x,p,U) if k>=0 else (-x,p.conjugate(),[u.conjugate() for u in U])
    @lru_cache(None)
    def coeff(self,k):
        t,p,U=self.eig(abs(k))
        return -t*math.sin(t)/(2*(.2/n)**2*m.transfer(abs(k)*self.step,n,self.on)[1])
    @lru_cache(None)
    def sym(self,k):return m.symbols(self.step*k,n)
    @lru_cache(None)
    def kernel(self,k,l):
        a,b,c=self.sym(k),self.sym(l),self.sym(self.band(k+l))
        return a[2]*b[2]*c[2]*(a[0]+b[0]+c[0])
    def model(self,A,P,g=.32):
        k=self.q
        t,p,X=self.eig(k)
        x,y=0j,0j
        z1,z2=0j,0j
        E0=0.;mu=0.
        for l in self.low:
            u=l+k
            a,_,U=self.eig(u);b,_,V=self.eig(l)
            F=self.kernel(u,-l)*g*A*A
            r=sum(self.coeff(i) for i in (l,u))
            E0+=A*A*r
            mu+=2*g*A*A*sum(self.sym(i)[0]*self.sym(i)[2]**2 for i in (l,u))
            x,y=0j,0j
            for f,v,w in zip(m.f(self.on),U,V):
                x,y=(2+.04*(f-self.sym(k)[0]))*x-y+.04*F*v*w,x
            cp=(y-x*p.conjugate())/(p-p.conjugate())
            cm=x-cp
            z1+=cp*geom(a+b-t,P)*cmath.exp(-1j*(P-1)*t)
            z2+=cm*geom(a+b+t,P)*cmath.exp(1j*(P-1)*t)
        return E0, mu*.32*P*P, self.coeff(k)*(abs(z1)**2+abs(z2)**2)/E0, .5*n*n*(mu*.8*P)**2/E0
if __name__=='__main__':
 for N,q,low in [(122880,504,(38352,59447,10298,34872,13774)),(122880,1252,(33370,8795,14529,57945,39106)),(122880,2530,(6938,39685,15108,31513)),(122880,3751,(39907,15330,5495)),(61440,1258,(3478,7552))]:
    for on in (1,0):
        r=Rule(N,q,low,on)
        E,X,share,M=r.model(5.e-7,16384)
        print(q,on,*[format(x,'.5g') for x in (E,X,share,M,share/M)])
