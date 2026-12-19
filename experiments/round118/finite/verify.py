"""Independent finite differences and slaving diagnostics."""
from run import *
def mean5(t,i):return mean(t[i//5*5:i//5*5+5])
def gradient(eps):
    k=K*eps*eps
    def id(s,x,z):return s*25+5*(x%5)+z%5
    def pairs(i):
        s=i//25
        x,z=divmod(i%25,5)
        return [(id(1-s,x+t,z),k) for t in (-1,1)]+[(id(1-s,x,z+t*x),k) for t in (-1,1)]+[(id(1-s,x,z),6*(1+K)-4*k)]
    def L(u,i):return sum(h*(u[i]-u[j]) for j,h in pairs(i))
    def P(u):return [mean5(u,i) for i in range(50)]
    def TP(u):
        p=P(u)
        return [y-L(p,i)/C for i,y in enumerate(p)]
    def J(u):
        p=P(u)
        return [y-L(p,i)/C for i,y in enumerate(u)]
    def potential(u):
        S=TP(u);v=J(u)
        b=[a/sqrt(eps*eps+a*a) for a in S]
        M=[.5*sum(h*(v[i]-v[j])**2 for j,h in pairs(i)) for i in range(50)]
        Y=[sum(h*(b[i]+b[j])*(v[i]-v[j]) for j,h in pairs(i)) for i in range(50)]
        d=[m*eps**2/(eps**2+a*a)**1.5 for a,m in zip(S,M)]
        return sum(a*m for a,m in zip(b,M)),[a+t for a,t in zip(TP(d),J(Y))],sum(d)
    u=[eps*(cos(i*.127)+.36*sin(.391*i)+.2) for i in range(50)]
    v=[eps*(sin(.1*i)+.2) for i in range(50)]
    E,F,m=potential(u)
    d=sum(x*y for x,y in zip(v,F))
    def est(h):return potential([x+h*y for x,y in zip(u,v)])[0]
    return dict(eps=eps,force=d,balance=sum(F)-m,errors=[(est(h)-est(-h))/(2*h*d)-1 for h in (1e-3,1e-4,1e-5)])
def top(g,u):
    s,t=[g*2*C*e[i]*u/sqrt(1+(e[i]*u)**2) for i in range(2)]
    p,q=a-s,b-t
    h,j=(q*f-25*g0)/(p*q-625),(p*g0-25*f)/(p*q-625)
    def eig(z,y):return .5*(z+y+sqrt((z-y)**2+2500))
    return dict(gamma=g,phi=u,h=h,j=j,even=eig(p,q),odd=eig(p-50,q+50),
               residual=max(abs(p*h+25*j-f),abs(25*h+q*j-g0)))
def probe(n,r,neutral):
    eps=1/n
    l=eps**2*cell(r)[1]
    a,b,c,d0=1,0,0,1
    p,q,r,s=0,0,0,0
    j=1-l/C if neutral else 1.
    for u,t in zip(U,e):
        h=2+.04*(fp(u)-l)
        k=.08*l*t*j*j
        p,q,r,s=h*p-r+k*a,h*q-s+k*b,p,q
        a,b,c,d0=h*a-c,h*b-d0,a,b
    theta=acos((a+d0)/2)
    return .001*(p+s)/(2*theta*sin(theta))
if __name__=='__main__':
    g0=g
    d=dict(top=[top(.001,u) for u in (-1e8,-1,0,1,1e8)],
           gradient=[gradient(h) for h in (1,1/16,1/256)],
           clock=[dict(eps=1/n,charged_1=probe(n,1,False),charged_2=probe(n,2,False),
                       neutral_same_eigenvalue=probe(n,1,True)) for n in (1,4,16,64,256,1024,2048)])
    print(d)
    (root/'checks.json').write_text(json.dumps(d,indent=2)+'\n')
