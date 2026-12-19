import numpy as np
from scipy.optimize import brentq
exec(open('kernel.py').read())
def D(x):return M(x)+G(x)
def J(x):return h*np.imag(D(x+1.e-18j))/2e-18
def R(x):return D(2*x)-4*D(x)
def roots():
 grid=np.linspace(.001,np.pi,65537);y=R(grid)
 return [brentq(R,grid[i],grid[i+1],xtol=1.e-15) for i in np.where(y[1:]*y[:-1]<0)[0]]
for h in 2.**-np.arange(9):
 for x in roots():
  print(*['%.10g'%v for v in (h,x,x/h,np.sqrt(D(x)),2*M(x)+M(2*x),J(2*x)-2*J(x),R(x))])
