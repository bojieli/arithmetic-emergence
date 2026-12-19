import numpy as np,sys
sys.path.insert(0,'../../round484/cone')
from symmetry import graph,perm
from scipy.special import expit
def plateau(x):
 t=(x/.4+1)/2;v=np.clip(t,1e-10,1-1e-10)
 z=expit(-1/v+1/(1-v))
 return 2*z-1,2.5*z*(1-z)*(1/v**2+1/(1-v)**2)
def Q(x,c,mode):
 r=np.sqrt(x@x/len(x))
 if mode=='proj':return c*c*np.eye(len(x))+(1-c*c)*np.outer(x,x)/(x@x)
 if mode=='relative':x=x/r
 d,_=plateau(x)
 return np.diag(1-(1-c*c)*d*d)+(1-c*c)*np.outer(d,d)/len(x)
def der(x,y,c,mode):
 # derivative of y^T B(x) y / 2 in x
 if mode=='proj':return (1-c*c)*(x@y)/(x@x)*(y-x*(x@y)/(x@x))
 r=np.sqrt(x@x/len(x)) if mode=='relative' else 1
 d,p=plateau(x/r);g=-(1-c*c)*p*y*(d*y-np.mean(d*y))/r
 if mode=='relative':g-=x*((x@g)/(x@x))
 return g
V,M=graph()
T,P=perm(V)
rng=np.random.default_rng(8466)
n=len(V);s=rng.choice([-1.,1.],n);v=np.ones(n)
x,y,z=rng.normal(size=(3,n))
for mode in ['absolute','relative','proj']:
 for c in [.9,1.1]:
    B=Q(x,c,mode)
    print(mode,c,'spectrum',np.linalg.eigvalsh(B)[[0,-1]])
    print('sign,graph,scale,smallfield',np.max(abs(Q(x*s,c,mode)-B*s[:,None]*s)),max(np.max(abs(Q(x[p],c,mode)-B[np.ix_(p,p)]))for p in T+P),np.linalg.norm(Q(x*4,c,mode)-B),np.linalg.norm(Q(v*1e-8,c,mode)-Q(s*1e-8,c,mode)))
    K=Q(s,c,mode)
    print('acoustic defect at nonplateau',np.linalg.norm(Q(.1*s,c,mode)@s-s),np.linalg.norm(der(.1*s,s,c,mode)))
    mu=np.linalg.eigvalsh(M)
    print('mode spectrum err',max(abs(np.linalg.eigvalsh(M*s[:,None]*s+.1*K)-np.sort(mu+.1*np.r_[1.,np.full(n-1,c*c)]))))
    fun=lambda t:y@Q(x+t*z,c,mode)@y/2
    dt=.0001
    print('variation',der(x,y,c,mode)@z,'fd abs err',abs(der(x,y,c,mode)@z-(fun(-2*dt)-8*fun(-dt)+8*fun(dt)-fun(2*dt))/(12*dt)))
# extended twisted graph, spatial side 10 and internal z size 5
dims=(10,10,5,10)
x,y,z,w=np.indices(dims)
def twist(a):
 return a[(-y)%10,x,(z-x*y)%5,w]
def shift(a):
 return a[(x+1)%10,y,(z+y)%5,w]
def flip(a):
 return a[-x,y,-z,w]
def average(a):
 a=np.broadcast_to(a.mean(axis=2,keepdims=True),dims)
 for axis in [0,1,3]:
    a=sum(np.roll(a,i,axis=axis)for i in range(-2,3))/5
 return a
def cost(a,c):
 E=0.
 for axis in [0,1,3]:
    u=np.roll(a,-5,axis=axis)
    d=plateau((a+u)/2)[0]
    g=u-a
    E+=np.sum(g*g-(1-c*c)*((d*g)**2-average(d*g)**2))
 return E
X=rng.normal(size=dims)
S=rng.choice([-1.,1.],(5,5,5,5))[x%5,y%5,z,w%5]
for c in [.9,1.1]:
 print('micro',c,'ratio',cost(X,c)/cost(X,1.),'symmetry relative errors',*[cost(Z,c)/cost(X,c)-1 for Z in [twist(X),shift(X),flip(X),S*X]])
 q=np.arange(5)*2*np.pi/5
 R=np.array(np.meshgrid(q,q,q,q)).reshape(4,-1)
 for h in [.05,.005,.0005]:
    delta=h*np.array([.48,.64,0.,.6])
    A=R+delta[:,None]
    m=np.prod((1+2*np.cos(A)+2*np.cos(2*A))/5,axis=0)
    eigen=(c*c+(1-c*c)*m*m)*np.sum((2*np.sin(5*A[[0,1,3]]/2)/(5*h))**2,axis=0)
    print(h,eigen[0],np.max(abs(eigen[1:]-c*c)))
# Jacobian singular norm for free principal spatial symbol, counter-zero band
d=np.array([-2,-1,0,1,2])
q=rng.uniform(-np.pi,np.pi,(50000,3))
q=np.vstack([q,np.zeros((1,3)),q[:1000]*.0001])
a=np.cos(q[:,:,None]*d).mean(-1)
da=(-d*np.sin(q[:,:,None]*d)).mean(-1)
dm=da*np.roll(a,1,axis=1)*np.roll(a,2,axis=1)
m=a.prod(-1)
for c in [.7,.9,1.1]:
 phi=np.sqrt(c*c+(1-c*c)*m*m)
 dp=((1-c*c)*m/phi)[:,None]*dm
 Jac=phi[:,None,None]*np.eye(3)*np.cos(2.5*q[:,:,None])+.4*np.sin(2.5*q[:,:,None])*dp[:,None,:]
 print('Jacobian max norm',c,np.linalg.svd(Jac,compute_uv=False)[:,0].max())
