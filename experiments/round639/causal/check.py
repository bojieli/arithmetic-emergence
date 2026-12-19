import numpy as np
from itertools import product
from scipy.special import logsumexp
from scipy.linalg import eigh
from scipy.stats import multivariate_normal
V=np.array(list(product(range(5),repeat=4)))
N=len(V)
I=np.eye(N)
def shift(a,b,c,d):
 return I[((V+[a,b,c,d]+V[:,0,None]*[0,0,b,0])%5)@[125,25,5,1]]
x,y,w=shift(1,0,0,0),shift(0,1,0,0),shift(0,0,0,1)
M=(6*I-x-x.T-y-y.T-w-w.T)/8
C=.75*I+.125*(w+w.T)
P=I+.2*(w+w.T-w@w-w.T@w.T)
s=np.ones(N);s[0]=-1
rng=np.random.default_rng(639)
u=rng.choice([-1,1],N)
signs=[np.ones(N),s,u]
def logdet(A):
 return 2*np.log(np.diag(np.linalg.cholesky(A))).sum()
for label,R,B in [('unit',I,I),('grad',I,C),('opposite',I,2*I-C),('balanced',I,P),('kinetic',C,I),('balancedK',P,I)]:
 A=np.linalg.inv(R)
 c=np.sqrt(eigh(B,A,eigvals_only=True))
 print(label,'speed, determinant ratio slopes, temporal flux ratios',c.min(),c.max(),[v@B@v/B.sum() for v in signs],[np.sqrt(v@R@v/R.sum()) for v in signs])
 for q in [1e-4,.2,1,5]:
    delta=np.array([.5*logdet(v[:,None]*M*v+q*B) for v in signs])
    print('q, DeltaF/T single, random',q,*(delta[1:]-delta[0]))
    if q==.2:
        H=s[:,None]*M*s+q*B
        spec=eigh(H,A,eigvals_only=True)
        assert min(spec)>0 and abs(np.log(spec).sum()-logdet(H)-logdet(R))<1.e-9
    if label in ['unit','kinetic','balancedK']: assert np.ptp(delta)<1.e-9
# The all-momentum spectral product is blind in classical equilibrium.
A=np.linalg.inv(C)
for q in [.1,1.0]:
 spectra=[eigh(v[:,None]*M*v+q*I,A,eigvals_only=True) for v in signs]
 print('kinetic q, single/ random spectrum sup differences',q,*[max(abs(f-spectra[0])) for f in spectra[1:]],'log product spread',np.ptp([np.log(f).sum() for f in spectra]))
print('kinetic entry ratio, two on-site signs agreement for velocities',C[0,1]/C[0,0],.5+np.arcsin(C[0,1]/C[0,0])/np.pi)
print('kinetic uniform/single/random low acoustic slopes',[N/(v@A@v) for v in signs])
# B(X) example at rho=1
def stiff(X):
 z=X/np.hypot(1,X)
 return I-.5*z[:,None]*M*z
for rho in [.25,1,3,1000]:
 H=stiff(rho*u)
 print('field B, rho, speeds, radial residual',rho,*np.sqrt(np.linalg.eigvalsh(H)[[0,-1]]),max(abs(H@u-u)))
 assert max(abs(H@u-u))<1e-12
# Nonlinear control at six macroscopic samples, periodic. Only one spatial direction needed.
X=rng.normal(size=(6,N));G=rng.normal(size=X.shape)
def pot(X):
 Y=X**2
 return ((Y@M)*Y).sum()/8
def grad(X,B):
 U=np.roll(X,-1,axis=0)-X
 return ((U@B)*U).sum()/2
def local(X):
 U=np.roll(X,-1,axis=0)-X
 mid=.5*(X+np.roll(X,-1,axis=0))
 Y=U*mid/np.hypot(1,mid)
 return (U*U).sum()/2-((Y@M)*Y).sum()/4
for v in [s,u]:
 print('change under mask, orig, scalar gradient, B(X), C gradient, C kinetic with p held, C kinetic with flipped p',
       pot(X*v)-pot(X),grad(X*v,I)-grad(X,I),local(X*v)-local(X),grad(X*v,C)-grad(X,C),0.,((G*v@C)*(G*v)-(G@C)*G).sum()/2)
 assert pot(X*v)==pot(X) and local(X*v)==local(X)
# Finite volume 5 W residues exactly, sites independent of x,y,z and a spatially constant cell.
W=np.roll(np.eye(5),1,axis=1)
R=.75*np.eye(5)+.125*(W+W.T)
H=(2*np.eye(5)-W-W.T)/8
S=np.array(list(product([-1,1],repeat=5)))
Q=rng.normal(size=(300,5))
weight=lambda Q: -.5*(Q*Q).sum(axis=-1)-.125*(((Q*Q)@H)*(Q*Q)).sum(axis=-1)
print('all 32 orthants nonlinear 5-W log-weight spread',np.ptp(logsumexp(weight(Q[:,None]*S),axis=0)))
# Driven by a common iid standard normal random number generator, independent samples of p and X.
# Importance proposal X ~ N(0,I), p~N(0,R^-1), T=1, regulator ||X||^2/2.
# CDF wall density at x0=x1=0 by independent 3D integration.
root=np.linalg.cholesky(R)
acc=[]
for b in range(72):
 z=rng.normal(size=(30000,5));v=rng.normal(size=z.shape)@root.T
 def quartic(x):return np.exp(-.125*np.sum((x*x@H)*(x*x),axis=-1))
 wt=quartic(z)
 w=z.copy();w[:,:2]=0
 wall=quartic(w).mean()/(2*np.pi)
 est=[]
 for dt in [.32,.16,.08]:
    x=z.copy();p=v.copy()
    def force(a):return -(a+.5*a*((a*a)@H))@R
    h=dt/6
    for _ in range(6):
        p+=h*.5*force(x)
        x+=h*p
        p+=h*.5*force(x)
    crossings=(np.sign(x[:,:2])-np.sign(z[:,:2]))/2
    est.append(np.mean(wt*np.prod(crossings,axis=1))/(dt*dt*wall))
 acc.append([wall/wt.mean(),*est])
acc=np.array(acc)
print('pair simulation T=1, target R01=.125. wall density, signed normal crossings at .32,.16,.08')
print('means',acc.mean(axis=0),'SE',acc.std(axis=0,ddof=1)/np.sqrt(len(acc)))
w=shift(0,0,0,1)
ex=np.linalg.eigvalsh(M-(2*I-w-w.T)/8)[::5]
el=(1-np.cos(np.arange(5)*2*np.pi/5))/4
mu=(ex[:,None]+el).ravel()
for sign in [-1,1]:
 b=np.broadcast_to(1+sign*el,(len(ex),5)).ravel()
 ratios=[]
 for q in np.geomspace(1e-5,1e5,101):
    p=1/(mu+q*b)
    ratio=4*q*(p.mean()*np.mean(mu*b*p)-np.mean(mu*p)*np.mean(b*p))
    ratios.append(ratio)
    if abs(np.log10(q))<.01:
        B=I+sign*(I-C)
        assert abs(np.expm1(logdet(s[:,None]*M*s+q*B)-logdet(M+q*B))-ratio)<1e-10
 print('gradient direction, min/max det ratio minus 1',sign,min(ratios),max(ratios))
 assert min(sign*np.array(ratios))>0
print('central W radius, R=C and A=C inverse entries',C[0,:5],np.linalg.inv(C)[0,:5])
for q in [.001,1.,1000]:
 H=M+q*stiff(np.ones(N))
 H2=u[:,None]*M*u+q*stiff(u)
 print('B(X) logdet ratio',q,logdet(H2)-logdet(H))
