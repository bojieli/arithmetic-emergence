import math as m, ctypes as C, ctypes.util, cmath, random, itertools
from functools import lru_cache
K=.20890894205034952
r=1+.04*(.2*m.log(84.79318771573914)-.8)
gamma=.032
eig=C.CDLL(ctypes.util.find_library("lapack")).zheev_
def plane(k,x,y):
    H=(C.c_double*50)()
    for j in range(5):
        H[12*j]=4-2*m.cos(y+m.tau*k*j/5)
        a=2*(5*j+(j+1)%5)
        b=2*(5*((j+1)%5)+j)
        H[a]=H[b]=-m.cos(x)
        H[a+1]=-m.sin(x); H[b+1]=m.sin(x)
    I=C.c_int;ref=C.byref
    W=(C.c_double*5)(); info=I()
    eig(b'N',b'U',ref(I(5)),H,ref(I(5)),W,(C.c_double*30)(),ref(I(15)),(C.c_double*15)(),ref(info))
    assert info.value==0
    return list(W)
def theta(l):
    u=.04*l
    a,b=1+r-u,1+1/r-u
    P=u*(a+b-2+u)*(a+b+a*b)
    Q=.04*(a+b-2+u)*(a+b+a*b)
    # θ'√λ from derivative of trace
    return 2*m.asin(.5*m.sqrt(P)),.08*(a+b)*(a*b-2)/m.sqrt(Q*(4-P))
def transfer(l):
    A,B,D,E=1.,0.,0.,1.
    for x in [r,1/r,1/r,r]:
        t=1+x-.04*l
        A,B,D,E=t*A-D,t*B-E,A,B
    T=m.acos(max(-1,min(1,(A+E)/2)))
    z=(cmath.exp(-1j*T)-A)/B
    u,v=1,z
    total=0
    for x in [r,1/r,1/r,r]:
        total+=abs(u)**2
        u,v=(1+x-.04*l)*u-v,u
    return T,.08*total/4/z.imag*m.sqrt(l)
def test():
    rng=random.Random(184)
    gap={k:plane(k,0,0)[0] for k in (1,2)}
    top=12*(1+K)
    err=[0,0];der=[]
    for i in range(1,10001):
        l=top*i/10000
        x=theta(l); y=transfer(l)
        der.append(x[1])
        err=[max(a,abs(b-c))for a,b,c in zip(err,x,y)]
    assert max(err)<1e-8
    print('g1 g2 min_der max_der max_theta_error max_der_error')
    print(' '.join('%.10g'%x for x in [*gap.values(),min(der),max(der),*err]))
    print('d pairs n samples min_T_over_Y2 max_high_fraction max_low_ratio_to_bound')
    for d in (4,5,6,9,10):
        s=3/d
        for b,n in itertools.product([1,d//2],[1,8,32,128]):
            e=1/n;h=1+K-K*e**2
            lo=[];hi=[];rat=[]
            for j in range(800):
                k=1+j%2
                modes=[k if i%2==0 else 3-k for i in range(b)]
                g=sum(gap[t] for t in modes)
                base=s*K*g;om0=theta(e**2*base)[0]/(.8*e)
                kind=j%8
                if kind<3:
                    q=[rng.uniform(-m.pi,m.pi) for _ in range(d)]
                elif kind==3:
                    q=[m.pi if j%16==3 else .999*m.pi for _ in range(d)]
                else:
                    q=[rng.uniform(-1,1)*e/5*10**(-rng.random()*2) for _ in range(d)]
                    if kind==4:q=[.2*e*.002]+[0.]*(d-1)
                    if kind==5:q=[.1*e*.01]*d
                    if kind==6:q=[.2*e*10**(-3*i/d)for i in range(d)]
                bands=[plane(t,q[2*i],q[2*i+1])for i,t in enumerate(modes)]
                L1=sum(f[(rng.randrange(5) if kind<=1 else 4 if kind==3 else 0)] for f in bands)+sum(4*m.sin(x/2)**2 for x in q[2*b:])
                assert L1>=g-1e-10
                Y2=s*h*sum(4*m.sin(2.5*x)**2 for x in q)/e**2
                l=e**2*(s*K*L1+Y2)
                t,deriv=theta(l);T=t/(.8*e)-om0
                R2=8*2.5*e*deriv/m.sqrt(l)
                if Y2<=9:
                    lo.append(T/Y2);rat.append(R2/(14/m.sqrt(s*K)))
                else:
                    hi.append(2*gamma*12*K*R2/T)
            assert min(lo)>.18 and max(hi)<.45 and max(rat)<1
            print(d,b,n,len(lo)+len(hi),'%.6g %.6g %.6g'%(min(lo),max(hi),max(rat)))
    print('d Sobolev Bernstein G sufficient_action')
    for d in (4,5,6,9,10):
        s=3/d;C=2*(d-1)/(d-2)/m.sqrt(d)
        B=(1.5/m.sqrt(s))**((d-4)/2)*(m.sqrt(d/(d-2))/C)**((d-4)/(d-2))
        G=2*gamma*12*K*(14/m.sqrt(s*K))*C*C*B/(s*m.sqrt(.18))
        print(d,'%.8g %.8g %.8g %.8g'%(C,B,G,4*.55*.372/G**2))
    # Periodic cell. Complex positive mode at t=0, normalized by total action.
    print('periodic d volume action phi energy energy_scaled_V0.2_over_M1.2')
    for d in (4,5,6):
        e=.125;s=3/d
        l=e**2*s*K*gap[1]
        u,v=1,0
        for x in [r,1/r,1/r,r]:u,v=(1+x-.04*l)*u-v,u
        a,b=0,1
        for x in [r,1/r,1/r,r]:a,b=(1+x-.04*l)*a-b,a
        z=(cmath.exp(-1j*theta(l)[0])-u)/a
        Q=gamma*s*K*gap[1]*.2*e/z.imag
        for V,M in itertools.product([5**d,10**d],[1,.01,.0001]):
            p=(Q*M/V/e**2)**.2
            E=V*e**2*p**6/6-Q*M*p/m.sqrt(1+p*p)
            assert E<0
            print(d,V,M,'%.8g %.8g %.8g'%(p,E,E*V**.2/M**1.2))
test()
