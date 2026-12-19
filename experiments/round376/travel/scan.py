import numpy as np,itertools
x=np.arange(5);f=np.array(list(itertools.permutations(x)))
U=np.roll(np.eye(5),1,axis=1)
a=2-2*np.cos(2*np.pi*(f[:,None,:]+x[None,:,None])/5)
aff=(np.diff(f,n=2,axis=1)%5==0).all(axis=1)
j=np.array([1,-4,6,-9,11,-14,16])
c=np.array([73920,13860,-9240,-2464,2016,264,-231])/78125
def B(p,kind):
 if kind==0:return np.exp(1j*p)
 return c@np.exp(1j*j*p)
def H(p,kind):
 z=2-2*np.cos(5*p)
 G=(z/25+z*z/300) if kind else 0
 M=(B(p,kind)*U+B(2*p,kind)*(U@U))/2
 return (a[...,None]*np.eye(5)+2*np.eye(5)-M-M.conj().T)/8+G*np.eye(5)
for kind in [0,1]:
 for p in [0,.01,.03,.06,.12,.24,.4,np.pi/5,np.pi/10]:
  e=np.linalg.eigvalsh(H(p,kind))
  delta=np.ptp(e[:,:,0],axis=1)
  print(kind,p,delta[aff].max(),delta[~aff].min(),delta.max(),sum(delta<1e-12),f[np.where(~aff)[0][delta[~aff].argmin()]])
