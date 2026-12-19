"""Finite graph and continuum operator checks. Standard library."""
import cmath,math,json,random
from math import sqrt,pi,sin,exp,cos
from pathlib import Path
alpha=.1

def levels(n,r,offset):
    # Magnetic period and fixed y momentum, x Bloch boundary comparison.
    p=12*n*n;L=p//abs(r);assert L*abs(r)==p
    angle=2*pi*r/p
    diag=[2+4*sin(angle*(j-L//2+offset)/2)**2 for j in range(L)]
    def eigen(order,boundary):
        d=diag[:];d[0]+=boundary;d[-1]+=boundary
        lo=0.;hi=9.
        for _ in range(60):
            mid=(lo+hi)/2
            count=0;inv=0.
            for val in d:
                z=val-mid-inv
                if abs(z)<1e-23:z=-1e-23
                count+=z<0;inv=1/z
            if count>order:hi=mid
            else:lo=mid
        return n*n*(lo+hi)/2
    out=[]
    for j in (0,1,2):
        lo=eigen(j,-1);hi=eigen(j,1)
        assert lo<=hi+1e-10
        out.append([lo,hi])
    return out

def field(n,r):
    B=pi*r/6;h=1/n
    s=sqrt(alpha**2+B**2)
    a=(alpha+s)/2
    O=sqrt(1+alpha+2*a)
    # Signed small root of the circular dipole cubic.
    poly=lambda w:w**3-(2*s+4*O*O)*w+4*abs(B)*O
    lo,hi=0.,O
    assert poly(hi)<0
    for _ in range(55):
        w=(lo+hi)/2
        if poly(w)>0:lo=w
        else:hi=w
    w=(lo+hi)/2*(1 if B>0 else -1)
    v=alpha/(s-B-w*w+2*O*w)
    assert abs(s+B-w*w-2*O*w-alpha*v)<1e-11
    # Symmetric gauge, w=0 plane. The two components have opposite charge.
    Kz=2*(1-exp(-alpha*h*h/2))/h**2
    err_g=err_d=0.
    for i in range(-8,9):
        for j in range(-8,9):
            x=i/4;y=j/4;z=complex(x,y)
            g=lambda x,y:exp(-a*(x*x+y*y)/2)
            def op(sign,mode):
                def F(x,y):return g(x,y)*(complex(x,y) if mode else 1)
                t=0j
                for d in (h,-h):
                    t+=cmath.exp(-.5j*sign*B*y*d)*F(x+d,y)
                    t+=cmath.exp(.5j*sign*B*x*d)*F(x,y+d)
                return (4*F(x,y)-t)/h**2+(Kz+1+alpha*a*abs(z)**2-O*O)*F(x,y)
            err_g=max(err_g,abs(op(1,False)))
            U=z*g(x,y)
            err_d=max(err_d,abs(op(1,True)-(w*w+2*O*w+alpha*(1+v))*U),
                      abs(v*op(-1,True)-((w*w-2*O*w)*v+alpha*(1+v))*U))
    return dict(B=B,a=a,Omega=O,w=w,v=v,standing_error=err_g,dipole_error=err_d/max(1.,abs(v)))

def impulse(n,r):
    # Start with a localized phase ramp and spatially constant time phase rate.
    # Gaussian is separable along W. Its Laplacian contributes only a real multiple
    # after integration in W, hence drops out of the total y momentum derivative.
    B=pi*r/6;h=1/n;k=.65;g=.65
    # normalized by L2 norm
    J=P=N=0.
    for i in range(-8*n,8*n+1):
        x=i*h;Y=cmath.exp(1j*B*x*h/2)
        for j in range(-8*n,8*n+1):
            y=j*h;X=cmath.exp(-1j*(k+B*y/2)*h)
            u=exp(-g*(x*x+y*y)/2)
            xp=u*X*exp(-g*h*(x+h/2));xm=u*X.conjugate()*exp(g*h*(x-h/2))
            yp=u*Y*exp(-g*h*(y+h/2));ym=u*Y.conjugate()*exp(g*h*(y-h/2))
            acc=(xp+xm+yp+ym-4*u)/h**2-(1+alpha*g*(x*x+y*y))*u
            J-=u*(xp-xm).imag/h
            P-=(acc.conjugate()*(yp-ym)).real/h
            N+=u*u
    return [J/N,P/N,abs(P+B*J)/N]
def stencils():
    rng=random.Random(141)
    err=0.;checks=0
    for n in [1,2,4]:
        p=12*n*n
        for _ in range(100):
            r=rng.randrange(p);t=2*pi*r/p
            i=rng.randrange(-30,31);z=rng.randrange(p)
            f=[complex(rng.random(),rng.random()) for _ in range(7)]
            full=[u*cmath.exp(1j*t*((z+k)%p)) for u,k in zip(f,[0,0,i,-i,0,0,0])]
            red=[u*cmath.exp(1j*t*k) for u,k in zip(f,[0,0,i,-i,0,0,0])]
            op=lambda a:n*n*(sum(a[:6])-6*a[-1])-(1-alpha*math.log(abs(a[-1])**2))*a[-1]
            err=max(err,abs(op(full)-cmath.exp(1j*t*z)*op(red)));checks+=1
    return dict(count=checks,error=err)

def main():
    data={'stencil':stencils(),'sectors':[]}
    for r in [1,-1,2,-2,3,-3]:
        for n in [2,4,8,16]:
            bands=[levels(n,r,offset) for offset in (0,.5)]
            f=field(n,r)
            j=impulse(n,r) if abs(r)==1 else None
            if r==1:print(n,bands[0][0],f,j)
            data['sectors'].append(dict(n=n,r=r,bands=bands,clock=f,impulse=j))
    for u in data['sectors']:
        v=next(y for y in data['sectors'] if y['n']==u['n'] and y['r']==-u['r'])
        assert u['bands']==v['bands']
        assert abs(u['clock']['w']+v['clock']['w'])<1e-12
        if u['n']==16:
            print(u['r'],u['bands'][0],u['clock']['w'],u['clock']['dipole_error'])
            for j,(lo,hi) in enumerate(u['bands'][0]):
                assert abs(hi-(2*j+1)*abs(u['clock']['B']))<.018
            assert u['clock']['dipole_error']<.01
    print(data['stencil'])
    Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=1)+'\n')
if __name__=='__main__':main()
