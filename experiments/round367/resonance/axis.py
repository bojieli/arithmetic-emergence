from bound import *
from scipy.optimize import brentq
def symbol7(k):
 z=4*np.sin(2.5*k)**2
 return (z+z*z/12)/25+sum(float(a)*np.sin(i*k/2)**2/2 for i,a in w.items())
def rows(k):
 return np.array([(np.exp(5j*k)-1)/5,4*np.sin(2.5*k)**2/np.sqrt(300)])
for r in [1,2]:
 m0=bands(r)[0]
 for a in [0,(2*r)%5]:
  b=bands(a)
  margin=np.min(abs(b**2-4*m0**2))
  print('radius',r,a,np.sqrt(margin/8))
  u=np.linalg.eigh(H(r))[1][:,0]
  x=np.linalg.eigh(H(a))[1]
  roots=[]
  for j,f in enumerate(b):
   def mismatch(k):return f*f+symbol7(2*k)-4*(m0*m0+symbol7(k))
   k=np.linspace(0,pi,2001);y=mismatch(k)
   for i in np.flatnonzero(y[:-1]*y[1:]<0):
    t=brentq(mismatch,k[i],k[i+1])
    amp=x[:,j]@(u*u)
    if abs(amp)<1e-8:continue
    e=m0*m0+symbol7(t)
    c=-3*e-(rows(t)@rows(t)+2*rows(2*t).conj()@rows(t))
    roots.append((t,j,amp,abs(amp*c),np.sqrt(e)))
  print('axial',r,a,sorted(roots)[:3])
