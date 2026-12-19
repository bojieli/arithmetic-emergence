"""Four ticks in real space on formal linear and quadratic coefficients."""
import cmath,math,json
from pathlib import Path
from model import *
def test(q,n,on,gamma,blend,phi):
    # A polynomial in exp(i q r) of degree at most four is sampled at 17 phases.
    N=17
    ps=[2*pi*k/N for k in range(N)]
    def coeff(x,k):return sum(a*cmath.exp(-1j*k*p) for p,a in zip(ps,x))/N
    def interp(x,p):return sum((coeff(x,k)*cmath.exp(1j*k*p)).real for k in range(-4,5))
    K=K0/n**2
    L=[(K,1),(1+K0-K,5)]
    D=[(.8*K,1),(.2*K,4)] if blend else L
    def apply(x):
        return [2*sum(w*(2*x[i]-interp(x,p+j*q)-interp(x,p-j*q)) for w,j in L) for i,p in enumerate(ps)]
    def filt(x):return [a-b/(12*(1+K0)) for a,b in zip(x,apply(x))]
    def rhs(x):
        z=filt(x)
        def point(i,p):
            v=z[i]
            return sum(2*w*((v-y)**2/2+(v+y)*(v-y)) for w,j in D for s in [-1,1] for y in [interp(z,p+s*j*q)])
        return [gamma*a for a in filt([point(i,p) for i,p in enumerate(ps)])]
    p,r=[eig(k*q,n,on)[1] for k in (1,-2)]
    def wave(u,v):return [2*(u*cmath.exp(1j*a)+v*cmath.exp(1j*(phi-2*a))).real for a in ps]
    x,z=wave(1,1),wave(p,r)
    y=t=[0.]*N
    for fj in f(on):
        x,z,y,t=([(2+.04*fj)*a-b-.04*c for a,b,c in zip(x,z,apply(x))],x,
                 [(2+.04*fj)*a-b+.04*(d-c) for a,b,c,d in zip(y,t,apply(y),rhs(x))],y)
    v=0.
    for k in (1,-1,2,-2):
        a,b,c,d=transfer(k*q,n,on)
        theta=eig(k*q,n,on)[0]
        X,Z,Y,T=[coeff(w,k) for w in (x,z,y,t)]
        v+=theta/(8*(.2/n)**2*math.sin(theta))*(2*c*X.conjugate()*Y+(d-a)*(X.conjugate()*T+Z.conjugate()*Y)-2*b*Z.conjugate()*T).real
    return v
if __name__=='__main__':
    out=[]
    for n,on,blend,dq in [(4,1,0,0),(4,1,1,0),(4,0,0,0),(2,1,0,.004),(8,1,0,-.051)]:
        q=resonance(n,on)+dq
        v=(test(q,n,on,.032,blend,0)-1j*test(q,n,on,.032,blend,pi/2))/2
        z=predict(q,n,on,.032,blend)[3]
        print(n,on,blend,dq,v,z,abs(v-z))
        assert abs(v-z)<1e-11
        out.append(dict(n=n,on=on,blend=blend,dq=dq,actual=[v.real,v.imag],pred=[z.real,z.imag],error=abs(v-z)))
    Path('direct.json').write_text(json.dumps(out,indent=2)+'\n')
