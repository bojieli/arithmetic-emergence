import sys,numpy as np
from pathlib import Path
J=np.array([1,4,6,9,11,14,16]);W=np.array([73920,13860,-9240,-2464,2016,264,-231])/78125
x=np.arange(5)
def M(r):
    T=np.roll(np.eye(5),1,axis=1)
    return (np.diag(4-2*np.cos(2*np.pi*r*x/5))-T-T.T)/8
for r,d in enumerate(sys.argv[1:],1):
 d=Path(d)
 p=np.fromfile(d/'profile20.bin',dtype='d')
 m,A,tb=p[:3]; y=p[3:8]; n=int(p[8]);psi=p[9:9+n]
 mu=m*m
 assert np.max(abs(M(r)@y-mu*y))<1.e-13
 nu,U=np.linalg.eigh(M(2*r));ov=y**2@U
 f=(mu+nu/2)*ov;direct=nu*ov**2/4
 static=direct-f*f/nu;rot=direct-f*f/(nu-4*mu)
 print('species',r,'m',m,'action',A,'binding time',tb)
 print('bands nu overlap direct static rotating')
 print(np.c_[nu,ov,direct,static,rot])
 print('coefficients',direct.sum(),static.sum(),rot.sum(),flush=True)
 # independently evaluate on real cell (x,z) for small amplitude. Fλ with fixed or relaxed doubled response.
 z=np.arange(5); phase=np.exp(2j*np.pi*r*z/5)
 def energy(u,b,S,eps,omega):
    q=S[:,None]+2*np.real(u[:,None]*phase+b[:,None]*phase**2)
    h=q-q.mean(axis=1,keepdims=True)
    F=q+.5*q*q-.5*(1-eps)*(h*h-(h*h).mean(axis=1,keepdims=True))
    a=np.fft.fft(F,axis=1)/5
    return .5*sum(np.vdot(a[:,j],M(j)@a[:,j]).real for j in range(5))-4*omega**2*np.vdot(b,b).real
 rng=np.random.default_rng(r)
 for _ in range(100):
    S=rng.normal(size=5)
    u=rng.normal(size=5)+1j*rng.normal(size=5)
    eps=rng.uniform()
    check=energy(u,u*0,S,eps,0)-energy(u,u*0,S,0,0)
    assert abs(check-eps**2*.25*np.vdot(u*u,M(2*r)@(u*u)).real)<1e-12
 print('energy checks passed')
 for a in [1e-2,3e-3,1e-3,1e-4,3e-5]:
    h=a*y
    vals=[]
    for omega in [0,m]:
        b=-a*a*U@(f/(nu-4*omega**2))
        vals.append((energy(h,b,np.zeros(5),1,omega)-energy(h,0*h,np.zeros(5),0,omega))/a**4)
    print('real cell',a,*vals)
 # direct localized quartic. Factor out u0 = sqrt(5/(2m)) amplitude. y axis phase from north shifts.
 for c,k in [(.8,0),(1,0),(1.25,0),(2,0),(1,[.115,.15][r-1])]:
    H=int(np.ceil(90/c))+2
    i=np.arange(-H,H+1)
    R=np.sqrt(i[:,None,None]**2+i[None,:,None]**2+i[None,None,:]**2)
    u=np.interp(c*R*100,np.arange(n),psi,right=0)*y[i%5,None,None]*c**1.5*np.sqrt(5/(2*m))
    b=u*u
    mdot=6*np.sum(b*b)
    for j,w in zip(J,W):
        a=np.sum(b[:-j]*b[j:])
        v=np.sum((b[:,:-j]*b[:,j:]).sum(axis=(1,2))*np.cos(2*np.pi*2*r*i*j/5))
        h=np.sum(b[:,:,:-j]*b[:,:,j:])*np.cos(2*k*j)
        mdot-=2*w*(a+v+h)
    directfull=mdot/32
    cell=direct.sum()*(b*b).sum()/sum(y**4)
    print('shape k c',k,c,'norm',b.sum(),'direct',directfull,'cell',cell,'direct/A',directfull/A,flush=True)
    if c==1 and k==0:
        for a in [1.,1.2]:
            print('amp',a,'direct',a**4*directfull,'nominal binding A/tb at unit launch',A/tb)
