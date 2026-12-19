"""Small periodic transverse and longitudinal detector check, independent of GPU."""
from response import *
def check(r):
    m=10; T=16
    sites=[(x,y,w) for x in range(m) for y in range(m) for w in range(m)]
    def j(x,y,w):return ((x%m)*m+y%m)*m+w%m
    phases=[cmath.exp(1j*tau*r*x/5) for x in range(m)]
    links=[]
    for x,y,w in sites:
        edges=[]
        for e in [-1,1,-5,5]:
            k=K if abs(e)==1 else 1.
            p=phases[x]**e if abs(e)==1 else 1.
            edges.extend([(j(x+e,y,w),k),(j(x,y+e,w),k*p),(j(x,y,w+e),k)])
        links.append(edges)
    def L(z):return [6*(K+1)*a-sum(t*z[i] for i,t in adj) for a,adj in zip(z,links)]
    def ip(a,b):return sum(x.conjugate()*y for x,y in zip(a,b))
    zero=[0j]*len(sites)
    J=[.05*cos(tau*x/m)+.25*sin(tau*w/m)+.1*cos(tau*(x+y)/m)+.4 for x,y,w in sites]
    def field(t):return [v*(1+.3*cos(t*.511)) for v in J]
    def advance(u,p,t,Lz,v):
        a=2+.04*fp(U[t%4])
        return [a*z-y+.04*(q-l) for z,y,l,q in zip(u,p,Lz,v)]
    z=[cmath.exp(1j*tau*w/m)*(1+.3*cos(tau*y/m)+.7*sin(tau*x/m)) for x,y,w in sites]
    p=[v*cmath.exp(.19j) for v in z]
    history=[];y=q=zero
    for n in range(T):
        l=L(z);s=field(n)
        history.append((z,l,s))
        b=L([u*v for u,v in zip(s,z)])
        force=[.001*(u*v+w) for u,v,w in zip(s,l,b)]
        p,z=z,advance(z,p,n,l,zero)
        q,y=y,advance(y,q,n,L(y),force)
    out=[]
    for thin in (False,True):
        d=[cmath.exp(1j*tau*w/m)*(x==y0==0 if thin else 1+.2*sin(tau*x/m)) for x,y0,w in sites]
        signal=ip(d,z)
        direct=ip(d,y)
        a=[.2*v for v in d]
        nxt=zero;pred=0j
        for n in reversed(range(T)):
            v,lv,s=history[n]
            la=L(a)
            pred+=.2*.001*sum(g*(f.conjugate()*h+t.conjugate()*u) for f,t,u,h,g in zip(a,la,v,lv,s))
            nxt,a=a,advance(a,nxt,n,la,zero)
        error=abs(pred/direct-1)
        assert error<1e-10
        out.append(dict(thin=thin,angle=-(direct/signal).imag,adjoint=-(pred/signal).imag,complex_relative=error))
    return out
if __name__=='__main__':
    out=[dict(r=r,detectors=check(r)) for r in (1,2)]
    print(out)
    Path('adjoint.json').write_text(json.dumps(out,indent=2)+'\n')
