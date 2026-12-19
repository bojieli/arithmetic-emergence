import numpy as np,sys,math
from fractions import Fraction
n=int(sys.argv[1])
d=np.array([1,4,6,9,11,14,16])
b=np.array([73920,13860,-9240,-2464,2016,264,-231])/78125
rng=np.random.default_rng(390+n)
x,z=np.indices((n,n))
r=np.array([i for i in range(1,n//2+1) if math.gcd(i,n)==1]*2)
A=np.repeat([.2,1.],len(r)//2)
q0=A[:,None,None]*np.cos(2*np.pi*r[:,None,None]*z/n+rng.uniform(0,6.28,(len(r),1,1)))
# M in the x,z plane is a convolution along x plus x-dependent convolution along z.
k=2*np.pi*np.fft.fftfreq(n)
symbol=sum(w*(1-np.cos(j*k)) for j,w in zip(d,b))/4
g=4*np.sin(2.5*k)**2
G=g/25+g*g/300
def force(q):
 f=q+.5*q*q
 U=np.fft.fft(f,axis=1)
 V=np.fft.fft(f,axis=2)
 L=np.fft.ifft(U*symbol[:,None],axis=1).real+np.fft.ifft(V*symbol[(x*z)%n],axis=2).real
 return (1+q)*L+np.fft.ifft(np.fft.fft(q,axis=1)*G[:,None],axis=1).real
a=-force(q0).mean(2)
expected=-A[:,None]**2*symbol[(r[:,None]*np.arange(n))%n]/2
assert np.max(abs(a-expected))<1e-12
for dt in [.125,.0625]:
 q=q0.copy();p=np.zeros_like(q);f=force(q)
 for it in range(1,round(64/dt)+1):
    p-=dt*.5*f;q+=dt*p;f=force(q);p-=dt*.5*f
    if it*dt not in [1,4,8,16,32,64]:continue
    y=q.mean(2)
    obs=1+abs(np.fft.rfft(y,axis=1))[:,1:].argmax(1)
    assert np.isfinite(q).all()
    for j,u in enumerate(obs):
        print(n,r[j],A[j],dt,it*dt,u,Fraction(int(u),n).denominator,np.std(y[j]))
