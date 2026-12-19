import numpy as np
from scipy.special import gammaln
from math import log,exp
from itertools import product
times=np.array([.5,1,1.5,2,2.5,3,4,6,8])
# Partial Fourier in y,z,w and cell x. For a single input at x=y=w=z=0,
# x matrix at phase kx, y-phase ky+rz*x, w shift kw. z initial contrast.
def hop(p,kind):
 if not kind:return 2-2*np.cos(p)
 return 2.08-2*(.12*np.cos(4*p)+.96*np.cos(p)-.08*np.cos(6*p)+.04*np.cos(5*p))
def get(f,L,kind):
 p=np.arange(L)*2*np.pi/L
 xx=p[:L//5];z=np.arange(5)*2*np.pi/5
 k=xx[:,None]+z
 V=np.exp(1j*np.arange(5)[:,None]*k[:,None,:])/np.sqrt(5)
 X=(V*hop(k,kind)[:,None,:])@V.conj().transpose(0,2,1)
 out=np.zeros((len(times),2,5))
 # precompute mean W response via Chebyshev interpolation where possible
 from scipy.fft import dct
 m=75
 nodes=np.cos(np.pi*(np.arange(m)+.5)/m)
 tab=np.cos(times[:,None,None]*np.sqrt(np.maximum(0,9*(1+nodes[:,None])+hop(p,kind))))
 coef=dct(tab.mean(axis=2),type=2)/m;coef[:,0]*=.5
 for r in [1,2]:
  mat=X[:,None]+np.eye(5)*hop(p[:,None]+z[r]*np.array(f),kind)[:,None,:]
  w,u=np.linalg.eigh(mat)
  resp=np.polynomial.chebyshev.chebval(w/9-1,coef.T)
  for j,(x,y) in enumerate([(4,1),(24,6)]):
   amp=np.exp(1j*(xx[:,None]*(x-x%5)+p*y))
   sig=((u[:,:,x%5,:]*u[:,:,0,:].conj()*resp).sum(axis=-1)*amp).mean(axis=(1,2))
   out[:,j]+=2*np.real(sig[:,None]*(1-np.exp(-1j*z[r]))*np.exp(1j*z[r]*np.arange(5)))/5
 return out
if __name__=='__main__':
 for kind in (0,1):
  for f in [[0,1,2,3,4],[0,1,0,0,1]]:
   a=get(f,120,kind);b=get(f,240,kind)
   print(kind,f,'max difference',abs(a-b).max())
   for t,v in zip(times,b):
    print(t,*abs(v).max(axis=1),v[1,0])
