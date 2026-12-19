import numpy as np,sys
sys.path.insert(0,'../../round718/mixing')
import cell
f='../../round654/formation/gaussian_1e-05.bin'
ids=np.fromfile(f,'i',625).reshape(125,5)
w=np.fromfile(f,'d',5,offset=2500)
M=np.einsum('i,cij->cj',w,np.eye(125)[ids])
assert np.array_equal(M,cell.M)
p=np.fromfile('pol.bin').reshape(2,125)
mu=.172745751406263
print('pol residual',abs(p@M-mu*p).max())
assert abs(p@M-mu*p).max()<1e-14
rng=np.random.default_rng(1087)
r=np.arange(1,125)
u=rng.normal(size=(125,124))*.4
v=rng.normal(size=u.shape)
def G(u):
 return .5*(1+u/r)*(M@(u*(2+u/r)))
X=1+u/r
J=.5*(v/r)*(M@(u*(2+u/r)))+X*(M@(X*v))
for h in [1e-2,1e-3,1e-4,1e-5,1e-6]:
 err=np.linalg.norm((G(u+h*v)-G(u-h*v))/(2*h)-J)/np.linalg.norm(J)
 print(h,'force rel error',err)
assert err<1e-9
for l in [1,2,3]:
 x=np.arange(0,403.)**(l+1)
 m=np.r_[(-1)**(l+1)*x[1],x[:-4]]
 lap=(16*(x[:-3]+x[2:-1])-30*x[1:-2]-m-x[3:])/12
 res=lap-l*(l+1)*x[1:-2]/np.arange(1.,401.)**2
 print('degree',l,'max polynomial residual',abs(res).max())
 assert np.all(res==0)
# Free l=3, two scalar amplitudes multiplying the polarizations.
dt=.2;h=2;r=np.arange(401)*h
q=r*(r/30.)**3*np.exp(-.5*r*r/625);q[r>=260]=0
u=np.array([q,q*0]);v=np.array([q*0,q])
rr=r[1:]
sig=.25*dt*np.maximum(0.,(rr-400)/400)**3
out=[]
def norm(j,s):
 return np.sum((s[:,1:j+1].T@p)**2)
for it in range(200001):
 a=u[:,1:]
 lap=(16*(u[:,:-1]+np.c_[a[:,1:],a[:,-1]])-30*a-np.c_[a[:,0],u[:,:-2]]-np.c_[a[:,2:],a[:,-1],a[:,-2]])/48
 ac=lap-a*(12/rr**2+mu)
 if not it%250:
    speed=v.copy()
    if it:speed[:,1:]=(a-v[:,1:])/dt+.5*dt*ac
    out.append([30000+it*dt,*[np.sqrt(h*4*np.pi/125*(norm(j,u)+6.25*norm(j,speed))) for j in (25,50,150)]])
 v[:,1:]=(2*a-(1-sig)*v[:,1:]+dt**2*ac)/(1+sig) if it else a+dt*v[:,1:]+.5*dt**2*ac
 u,v=v,u
np.savetxt('free3.csv',out,delimiter=',')
out=np.array(out)
print('free3 start',out[0],'relative late r100',np.median(out[700:800,2])/out[0,2])
