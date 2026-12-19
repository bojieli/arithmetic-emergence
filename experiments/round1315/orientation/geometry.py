import numpy as np,re
from pathlib import Path
def vec(k):
 return np.fromstring(re.search(k+r'\[\d+\]=\{([^}]+)',Path('graph.h').read_text())[1],sep=',')
M=np.eye(125)*.5
for k in ['nx','px','ny','py']: M[np.arange(125),vec(k).astype(int)]-=.125
e,V=np.linalg.eigh(M)
m0,m1,m2=.4156269377774534,.3594356706798569,.6724985119639574
j=np.arange(125)
x,y,z=j//5%5,j//25,j%5
phase=lambda n:np.exp(2j*np.pi*n/5)
v=vec('r1')[::5]
C=np.column_stack([v[(x+k)%5]*phase(z+k*y) for k in range(5)])
X=phase(x);Y=phase(y)
assert abs(M@C-m1*m1*C).max()<1e-12 and abs(C.conj().T@C/125-np.eye(5)).max()<1e-12
assert abs(M@X-m0*m0*X).max()<1e-12
P=V[:,abs(e-m2*m2)<1e-10]
def sv(t):
 a=(X+np.exp(1j*t)*Y)/np.sqrt(2)
 u,s,b=np.linalg.svd(P.T@(a[:,None]*C)/np.sqrt(125),full_matrices=False)
 return a,s,b.conj().T
if __name__=='__main__':
 print('spectrum',np.unique(np.sqrt(np.maximum(0,e)).round(8),return_counts=True))
 print('single',np.linalg.svd(P.T@(X[:,None]*C)/np.sqrt(125),compute_uv=False))
 for t in np.arange(6)*np.pi/10:print(t,sv(t)[1])
a,s,b=sv(0)
def orient(u):
 return u*np.exp(-1j*np.angle(u[np.argmax(abs(u))]))
dark=orient(C@b[:,-1])
bright=orient(C@b[:,0])
if __name__=='__main__':
 for label,p,q in [('base',X,C[:,0]),('null',a,dark),('max',a,bright)]:
  print(label)
  for name,r in [('sum',p*q),('ordinary',p*p),('central',q*q),('diff',p*q.conj())]:
   print(name,[(round(np.sqrt(max(0,u)),5),round(np.linalg.norm(V[:,abs(e-u)<1e-8].T@r)/np.sqrt(125),5)) for u in np.unique(e.round(10)) if np.linalg.norm(V[:,abs(e-u)<1e-8].T@r)>1e-8])
