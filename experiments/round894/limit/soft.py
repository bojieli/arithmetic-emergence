from check import *
from scipy.integrate import simpson
for e in [-a,a]:
 A=3+2*e
 for L in [8,16,32,64,128]:
  r=1/L
  x=np.linspace(-r,A+r,65537)
  j,_=coeff(x,e,r)
  w1,w2=inv(x,e)[1:]
  sch=np.gradient(w2,x,edge_order=2)/w1-1.5*(w2/w1)**2
  print('sign, L, exact and limiting values for soft λ=1,3, fixed ω=.5')
  vals=[]
  for lam in [1,3,L*.5]:
   factor=np.sin(lam*(A+r-x))/lam
   vals.extend([simpson(-L**2*j*factor,x=x),simpson(-2/3*sch*factor,x=x)])
  print(np.sign(e),L,*np.round(vals,9))
