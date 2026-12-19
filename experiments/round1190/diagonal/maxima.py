import sys
sys.path.insert(0,'../../round1188/front')
from bands import *
from scipy.optimize import brentq
from itertools import product
def gradient(k,r,a,sign=1):
 d=2*np.sin(k/2)
 t=np.linalg.norm(d,axis=-1,keepdims=True)
 def f(b):return (c*(c*t+b)+a*t)/np.hypot(c*t+b,np.sqrt(a)*t)
 return .5*(f(r)+sign*f(-r))*np.sin(k)/t
def stiffness(k,r,a):
 G=np.exp(1j*k)-1
 M=np.eye(4,dtype=complex)*r*r
 M[0,0]=(B+a)*np.vdot(G,G)
 M[1:,0]=G*r*np.sqrt(a)
 M[0,1:]=M[1:,0].conj()
 return M
def test():
 rng=np.random.default_rng(1190)
 for total in [False,True]:
  amax=.25*mus[-1]/(3 if total else 1)
  for d in [1,2,3]:
   threshold=max((brentq(lambda rr:peak(rr,.25*m/(3 if total else 1),1)[1]-c,.0001,1)*np.sqrt(d),m) for m in mus[1:])
   print('fixed norm',total,'active',d,'threshold,mu',*threshold)
   for r in [.1,.4,.5,.6,.7,1]:
    vmax,k,m=max((peak(r/np.sqrt(d),a,1)[1],peak(r/np.sqrt(d),a,1)[0],m) for m in mus[1:] for a in [amax*m/mus[-1]])
    print('r',r,'maximum',vmax,'k per axis',k,'mu',m)
    a=amax*m/mus[-1]
    kv=np.r_[np.full(d,k),np.zeros(3-d)]
    assert abs(np.linalg.norm(gradient(kv,r,a))-vmax)<1e-11
    modes=rng.uniform(-np.pi,np.pi,(5000,3));modes[:,d:]=0
    assert np.linalg.norm(gradient(modes,r,a),axis=1).max()<vmax+1e-9
    assert np.linalg.norm(gradient(modes,r,a,-1),axis=1).max()<c+1e-9
 err=0
 for m in mus[1:]:
  for r in [.1,.5,1.]:
   a=m*.25
   for k in [*rng.uniform(-np.pi,np.pi,(24,3)),np.full(3,peak(r/np.sqrt(3),a,1)[0])]:
    def w(z):return np.sqrt(np.linalg.eigvalsh(stiffness(z,r,a))[[0,-1]])
    step=1e-5
    measured=np.array([(w(k+e)-w(k-e))/(2*step) for e in np.eye(3)*step])
    target=np.stack([gradient(k,r,a,-1),gradient(k,r,a,1)],axis=1)
    err=max(err,abs(measured-target).max())
 print('max gradient error',err)
 assert err<1e-7
if __name__=='__main__':test()
