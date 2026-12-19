import numpy as np,csv
from scipy.integrate import solve_ivp
S=np.polynomial.Polynomial([0,0,0,10,-15,6]).integ();t=np.arange(1025)/4;c=np.sqrt(.95);x=np.clip((c*t-96)/32,0,2);J=np.where(x<=1,S(x),2*S(1)-S(2-x))*32/c
def solve(delta,m):
 def f(s,w):
  a,b=w
  v=max(0,1-abs(c*s-128)/32)
  R=1+2*delta*v**3*(10-15*v+6*v*v)
  zz=60*v*(1-v)*(1-2*v)/(32**2)
  return [-1j*.95*a*a/(m*R)+2j*m*delta*zz,-.5j*.95*a/(m*R)]
 g=solve_ivp(f,[0,256],[1/144+0j,0j],t_eval=t,method='DOP853',rtol=1e-11,atol=1e-13,max_step=.125)
 assert g.success and min(g.y[0].real)>0
 tau=t+2*delta*J
 return (-.5*np.arctan(.95*tau/(144*m))-g.y[1].imag)/m
rows=[]
for delta in [.2,-.2]:
 tau=t+2*delta*J
 e,f=[solve(delta,np.sin(np.pi*k/5)/np.sqrt(2)) for k in (1,2)]
 for start in [0,200]:
  w=np.where(t>=start)[0];i,j=np.where(tau[w][None,:]-tau[w][:,None]>=32-1e-10);i=w[i];j=w[j]
  def peak(z):
   y=1e6*(z[j]-z[i])/(tau[j]-tau[i])
   return y[abs(y).argmax()]
  rows.append(dict(delta=delta,start=start,first=peak(e),second=peak(f),gap=peak(f-e),offset1=e[960],offset2=f[960]))
  print(rows[-1])
with open('limit.csv','w') as g:
 w=csv.DictWriter(g,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
