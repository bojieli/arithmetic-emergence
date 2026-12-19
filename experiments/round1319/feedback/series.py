from pathlib import Path
import sys,numpy as np
sys.path.insert(0,'../../round1315/orientation')
from geometry import M,m0,m1,x,y,z,phase
root=Path('../../round1316/interference')
profiles=np.loadtxt(root/'profile.txt')
pairs=np.loadtxt(root/'carriers.txt').reshape(8,4,125)
freq=np.loadtxt(root/'params.txt')[:2]
m=np.array([m0,m1])
W=np.stack([(np.sqrt(5)*((x+k)%5==0)-1)*phase(z+k*y) for k in range(5)],axis=1)
W/=np.sqrt((abs(W)**2).mean(axis=0))
assert np.max(abs(W.conj().T@W/125-np.eye(5)))<1e-12
def launch(case,n,s,f):
 t=np.arange(n)*2j*np.pi/n
 d=np.exp(t[:,None]+t[None,:]).ravel()
 a,b,c,h=pairs[case]
 u=np.exp(t[:,None,None])*(a+1j*b)
 v=np.exp(t[None,:,None])*(c+1j*h)
 r=profiles[:,0]
 rho,A,B=[np.interp(10/s,r,col)/s**2 for col in profiles.T[1:]]
 om=np.sqrt(m*m-(m*m-freq*freq)/s**2)
 X=1-rho+f*(A*u.real+B*v.real)
 V=f*(om[0]*A*u.imag+om[1]*B*v.imag)
 def coeff(q):return (d.conj()@q)@W.conj()/(125*n*n)
 return X.reshape(-1,125),V.reshape(-1,125),coeff
def force(X):return -.5*X*((X*X)@M)
def jac(X,v):return -.5*v*((X*X)@M)-X*((X*v)@M)
def derivatives(X,V):
 F=force(X)
 return X,V,F,jac(X,V),jac(X,F)-2*V*((X*V)@M)-X*((V*V)@M)
def local(X,V,t):
 dt=t/16
 for i in range(16):
  a=force(X);b=force(X+V*(dt/2));c=force(X+(V+a*(dt/2))*(dt/2));d=force(X+(V+b*(dt/2))*dt)
  X=X+dt*(V+(a+b+c)*dt/6)
  V=V+(dt/6)*(a+2*b+2*c+d)
 return X
if __name__=='__main__':
 for s in [1,1.5]:
  for case in [0,3,5]:
   for f in [1,.5,.25]:
    refs=[]
    for n in [8,11]:
     X,V,proj=launch(case,n,s,f)
     refs.append(np.array([proj(q) for q in derivatives(X,V)]))
    err=np.max(abs(refs[0]-refs[1]))
    assert err<1e-14
    norms=np.linalg.norm(refs[0],axis=1)
    print(s,case,f,'orders 2,3,4',*norms[2:],'phase grid difference',err)
    if case==3:
     assert norms[:4].max()<1e-14
     if f==1:
      peak=norms[4]
      for t in [.5,.25,.125]:
       value=proj(local(X,V,t)+local(X,V,-t)-2*X)*12/t**4
       print('local even fourth derivative at step',t,'relative error',np.linalg.norm(value-refs[1][4])/peak)
     print('scaled',norms[4]/f**4)
    if case==0:assert norms[2]>1e-7
