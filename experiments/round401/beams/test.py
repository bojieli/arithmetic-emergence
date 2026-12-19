import sys,numpy as np
from scipy.fft import rfftn,irfftn
r=int(sys.argv[1]);h=float(sys.argv[2]);dt=float(sys.argv[3])
k=2*np.pi/240;p=8*k
def M(x):
 c=np.cos(x)
 P=[55520,192512,658688,962560,1093120,4587520,7827456,98304,-2703360,21626880,43253760,30277632,7569408]
 return (2*np.sin(x/2)**2)**4*np.polynomial.polynomial.polyval(c,P)/312500
def G(x):
 v=4*np.sin(2.5*x)**2
 return (v/25+v*v/300)/h**2
n=int(240/h);nx=5 if r else n//8
x=np.arange(nx)[:,None,None];w=np.arange(n)[None,:,None]*h
z=np.arange(5 if r else 1)[None,None,:]
theta=2*np.pi*r*z/5 if r else p*h*x
if r:
 u=np.roll(np.eye(5),1,1)
 vals,vecs=np.linalg.eigh((np.diag(4-2*np.cos(2*np.pi*r*np.arange(5)/5))-u-u.T)/8)
 amp=vecs[:,0,None,None]*np.sqrt(5)
 mi=vals[0]+M(k*h);om=np.sqrt(mi+G(k*h))
else:
 amp=1.
 mi=M(k*h)+M(p*h);om=np.sqrt(mi+G(k*h)+G(p*h))
mo=M(2*k*h);out=mo+G(2*k*h);tf=(1-np.cos(60*np.sqrt(out)))/out
expect=(mi+.5*mo)/om**2
Q=2*amp*np.cos(theta)*np.cos(k*w)
P=2*amp*om*np.sin(theta)*np.cos(k*w)
assert abs(np.mean((Q*om)**2+P*P)/(2*om**2)-1)<1e-10
# Translation-invariant axes in Fourier space. The y shifts are applied directly.
kx=2*np.pi*np.fft.fftfreq(nx)[:,None,None];kw=2*np.pi*np.fft.rfftfreq(n)[None,:,None]
def kernel(q):
 return sum(c*4*np.sin(q*j/2)**2 for c,j in zip([73920,13860,-9240,-2464,2016,264,-231],[1,4,6,9,11,14,16]))/625000
m=kernel(kx)+kernel(kw);g=G(kx)+G(kw)
assert abs(m-M(kx)-M(kw)).max()<1e-12
def apply(v,s):return irfftn(rfftn(v,axes=(1,2))*s,axes=(1,2))
def op(v):
 y=apply(v,m)
 if r:
    for i in range(5):
        b=v[:,i]
        y[:,i]+=(2*b-np.roll(b,i,axis=-1)-np.roll(b,-i,axis=-1))/8
 return y
def force(q):return (1+q)*op(q+.5*q*q)+apply(q,g)
a=np.array([.001,-.001,.0005,-.0005])[:,None,None,None]
q=a*Q;mom=a*P
def read(q):
 vals=2*np.mean((q[::2]+q[1::2])*.5*np.cos(2*k*w),axis=(1,2,3))
 return vals/a[::2,0,0,0]**2/om**2
f=force(q)
initial=read(f)
for t in range(round(60/dt)):
 mom-=dt*.5*f;q+=dt*mom;f=force(q);mom-=dt*.5*f
meas=-read(q)/tf
print(r,h,dt,expect,*initial,*meas,*(meas/expect-1),flush=True)
