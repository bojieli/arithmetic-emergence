import numpy as np
d=np.fromfile('source2/profile20.bin')
m,A,tb=d[:3];vec=d[3:8];n=int(d[8]);psi=d[9:9+n]
for h in [.5,.25]:
 r=h*np.arange(int(3500/h)+2)
 for label in ['base','dirty','gauss']:
  u=np.interp(r,np.arange(n)/100,psi)
  if label=='gauss':u=np.exp(-.75*(r/20)**2)
  u*=np.sqrt(A/(4*np.pi*h*np.sum(r*r*u*u)))
  for a in [1.,1.2]:
   w=a*np.sqrt(10/m)*vec[None,:,None]*u[:,None,None]
   z=np.arange(5)*4*np.pi/5
   q=w*(np.cos(z)+.001*(label=='dirty')*np.cos(z/2));p=w*m*np.sin(z)
   G=np.diff(q,axis=0)/h
   # energy normalized independently by first stored R80, and analytic free reference
   np.r_[m,m*A*a*a,q.ravel(),p.ravel()].tofile(f'{label}_{a}_{h}.bin')
