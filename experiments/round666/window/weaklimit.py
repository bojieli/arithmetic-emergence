import numpy as np
from scipy.integrate import solve_bvp
from scipy.linalg import eigh_tridiagonal
m=.4156269377774534
x=np.linspace(0,40,1001)
def ode(x,y):
 F,G,U,V=y
 return np.stack([G,F*(1-U),V,-F*F])
def bc(a,b):
 return np.array([a[1],a[3],b[0],b[2]+40*b[3]])
F=1/(np.cosh(.59*x)**.9)
U=1.94/np.sqrt(1+.3*x*x)
y=np.stack([F,np.gradient(F,x),U,np.gradient(U,x)])
sol=solve_bvp(ode,bc,x,y,S=np.diag([0.,-2.,0.,-2.]),tol=3e-9,max_nodes=20000)
assert sol.success and sol.y[0,0]>.1
print('F0,U0,xU_inf',sol.y[0,0],sol.y[2,0],40*sol.y[2,-1])
for h in [.02,.01,.005]:
 r=np.arange(h,40,h)
 U=sol.sol(r)[2]
 for a in [m,.81765014,.67249851,.62228279,.35943567,.92885097]:
  q=a/m
  E=eigh_tridiagonal(2/h**2-q*q*U,-np.ones(len(U)-1)/h**2,eigvals_only=True,select='i',select_range=(0,3))
  ratio=-E/q
  print(h,a,ratio)
