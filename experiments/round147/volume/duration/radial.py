from trial import *
cut=tau/5;focus=34.35;R=4.
def setup():
    data=leg(72,0.,cut);q=leg(32,0.,R);n=len(data)
    w=[hypot(mass,speed*x) for x,b in data];td=[4.95,4.05]
    B=[[sqrt(2*d*b/pi)*sin(r*x) for r,d in q]for x,b in data]
    A=array('d',[0.])*(2*n*n)
    for i,y in enumerate(B):
        for j in range(i+1):
            v=sum(x*t for x,t in zip(y,B[j]))*sum(cos(a*(w[i]-w[j]))for a in td)/len(td)
            put(A,n,j,i,v)
    vals,vec=solve(A,n,True);f=vec[-1]
    y=[p.real*(1 if f[0].real>0 else -1)for p in f]
    assert max(abs(a.imag)for a in f)<1.e-12
    return dict(roots=vals,weights=y)
def extension():
    result=json.loads(Path('recipe.json').read_text())
    data=leg(72,0.,cut);q=leg(32,0.,R);td=[4.95,4.05]
    wz=[(x,hypot(mass,speed*x),sqrt(b)*a)for (x,b),a in zip(data,result['weights'])]
    def value(p):
        omega=hypot(mass,speed*p)
        z=[(x,a*sum(cos(t*(w-omega))for t in td)*.5)for x,w,a in wz]
        return 2/pi/result['roots'][-1]*sum(((sin(p*r)/p)if p else r)*d*sum(a*sin(x*r)for x,a in z)for r,d in q)
    return value
def lattice(L):
    N=L//5;f=extension()
    v=[f(tau/L*sqrt(i))for i in range(N*N+1)]
    s=fsum(abs(v[i*i+j*j+k*k])for i in range(-N,N+1)for j in range(-N,N+1)for k in range(-N,N+1)if i*i+j*j+k*k<=N*N)
    return [(.4/s)*x*exp(1j*focus*hypot(mass,speed*tau/L*sqrt(i)))for i,x in enumerate(v)]
def check(n,z):
    x=leg(n,0.,cut);r=leg(z,0.,R)
    base=extension()
    y=[base(p)*p for p,d in x];omega=[hypot(mass,speed*p)for p,d in x]
    power=fsum(v*v*d for v,(_,d)in zip(y,x));charge=fsum(w*v*v*d for v,(_,d),w in zip(y,x,omega))
    V=[[sqrt(2*e/pi)*sin(p*b)*d*v for v,(p,d)in zip(y,x)]for b,e in r]
    def sample(t):
        a=[exp(-1j*t*w)for w in omega];b=[y*w for y,w in zip(a,omega)]
        u=sum(s*p*d*v for s,(p,d),v in zip(a,x,y))
        v=sum(s*p*d*g for s,(p,d),g in zip(b,x,y))
        I=Q=0
        for row in V:
            F=sum(g*k for g,k in zip(row,a))
            P=sum(g*k for g,k in zip(row,b))
            I+=abs(F)**2;Q+=(F.conjugate()*P).real
        return [I/power,Q/charge,abs(u),(v/u).real]
    steps=[sample(j*.05)for j in range(100)]
    w0=mass;w1=hypot(mass,speed*cut)
    margin=(w1-w0)**2*.05**2/8
    lo=[min(t[j]for t in steps)for j in range(4)]
    return dict(n=n,z=z,power=power,charge=charge,floor=lo,lower=[lo[0]-margin,lo[1]-margin*w1*power/charge],
           extended={str(t):sample(t) for t in (5.,5.5,6.,8.,10.,34.35)},steps=steps)
if __name__=='__main__':
    if not Path('recipe.json').exists():Path('recipe.json').write_text(json.dumps(setup(),indent=1)+'\n')
    out=[check(*v)for v in ((72,32),(96,64),(128,96))]
    Path('radial.json').write_text(json.dumps(out,indent=1)+'\n')
    for z in out:print(z['n'],z['floor'],z['lower'],z['power'],z['charge'])
