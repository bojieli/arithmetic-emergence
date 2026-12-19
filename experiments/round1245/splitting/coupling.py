import sys
sys.path.insert(0,'../../round1240/ground')
from check import *
from scipy.special import erf
m=np.sqrt(m2)
eig,V=np.linalg.eigh(M)
modes=np.unique(np.round(eig,10))
proj=[(max(ev,0),V[:,abs(eig-ev)<1e-8]@V[:,abs(eig-ev)<1e-8].T) for ev in modes]
def D(a,b):return a*(M@b)+b*(M@a)+M@(a*b)
def direct(a,b):return a*(M@(b*b.conj()))+b*(M@(a*b.conj()))+b.conj()*(M@(a*b))
def terms():
 a,b=F
 yield 'direct',0,0,np.mean(a*direct(a,b)).real
 for kind,x,y,z in [('static',b,b.conj(),a),('sum',a,b,b.conj()),('diff',a,b.conj(),b)]:
  for ev,P in proj:
   coeff=-np.mean(a*D(z,P@D(x,y)))
   if abs(coeff)>1e-9:yield kind,ev,P,coeff.real
def profiles(kind,h=.25):
 r=np.arange(h,224+h/2,h)
 if kind=='ground':
  sol=solve();w=dim(sol)[-1]
  A,G,U=profile(sol,r)
 else:
  W=16;G=A=.08*np.exp(-.5*(r/W)**2)
  U=.5*m2.sum()*.08**2*np.sqrt(np.pi)*W**3*erf(r/W)/(4*B*r)
  w=m
 return r,A,G,U,w
def local(kind,w=None):
 r,A,G,U,ws=profiles(kind)
 if w is None:w=ws
 E=lambda j:dict(static=0,sum=sum(w),diff=w[0]-w[1])[j]
 I=np.sum((r*A*G)**2)/np.sum((r*A)**2)
 parts={}
 for j,ev,P,g in terms():
  v=g if j=='direct' else g/(ev-E(j)**2)
  parts[j]=parts.get(j,0)+v*I/(4*w[0])
 return parts
if __name__=='__main__':
 for j,e,P,z in terms(): print(j,e,z)
 for kind in ['ground','gauss']:
  p=local(kind)
  print(kind,p,sum(p.values()))
