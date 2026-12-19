from jobs import *

def linear(a,y):
    # Gaussian elimination with row pivoting.
    n=len(y)
    z=[r[:]+[v] for r,v in zip(a,y)]
    for i in range(n):
        j=max(range(i,n),key=lambda k:abs(z[k][i]))
        assert abs(z[j][i])>1e-9
        z[j],z[i]=z[i],z[j]
        z[i]=[v/z[i][i] for v in z[i]]
        for j in range(n):
            if i!=j:z[j]=[p-z[j][i]*q for p,q in zip(z[j],z[i])]
    return [r[-1] for r in z]

def residual(a,x,y):
    return max(abs(sum(v*w for v,w in zip(r,x))-s) for r,s in zip(a,y))

def coefficient(top,q):
    c=job(top,q,1,1)
    om=c['frequency'];theta=om*h
    phase=cmath.exp(-1j*theta)
    seq=[A,B,-B,-A,-A,-B,B,A]
    def idx(t,x):return (t%8)*5+x%5
    def op(m):
        # Even orders always have checker parity.
        upper=(top or m%2==0)
        a=[[0j]*40 for _ in range(40)]
        for t,u in enumerate(seq):
            for x in range(5):
                i=idx(t,x);L=lam(m*q)+K*(4-2*cos(tau*m*x/5))
                diag=C-L if upper else L
                coupling=K if upper else -K
                a[i][idx(t+1,x)]=phase**m/h**2
                a[i][idx(t-1,x)]=phase**(-m)/h**2
                a[i][i]=diag-fp(u)-2/h**2
                a[i][idx(t,x-1)]=a[i][idx(t,x+1)]=coupling
        return a
    p=[];past=complex(*c['previous']);v=1.
    for t,u in enumerate(seq):
        p.extend(.5*s*v*phase**(-t) for s in c['cell'])
        v,past=(2+h*h*(fp(u)-c['eigen']))*v-past,v
    d2=[.2/seq[j//5] for j in range(40)]
    d3=[-.2/seq[j//5]**2 for j in range(40)]
    r0=[f*abs(a)**2 for f,a in zip(d2,p)]
    r2=[f*a*a/2 for f,a in zip(d2,p)]
    L0,L2=op(0),op(2)
    b0=linear(L0,r0);b2=linear(L2,r2)
    e=max(residual(op(1),p,[0]*40),residual(L0,b0,r0),residual(L2,b2,r2))
    assert e<1e-10
    source0=sum(f*abs(a)**2*b for f,a,b in zip(d2,p,b0))
    source2=sum(f*a.conjugate()**2*b for f,a,b in zip(d2,p,b2))
    source3=sum(.5*f*abs(a)**4 for f,a in zip(d3,p))
    slope=0j
    for t in range(8):
        for x in range(5):
            slope+=p[idx(t,x)].conjugate()*1j*(p[idx(t-1,x)]/phase-p[idx(t+1,x)]*phase)/h
    g=(source0+source2+source3)/slope
    assert abs(g.imag)<1e-10
    return dict(top=top,q=q,g=g.real,contributions=[(z/slope).real for z in (source0,source2,source3)],
        residual=e,omega=om,curvature=c['curvature'],cell=c['cell'],previous=c['previous'],p=p,b0=b0,b2=b2)
if __name__=='__main__':
    for top in (False,True):
        for q in (.16,2*pi/40,0.):
            c=coefficient(top,q)
            print(top,q,c['g'],c['contributions'],c['curvature'])
