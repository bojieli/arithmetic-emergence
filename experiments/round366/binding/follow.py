import numpy as np
from radial import solve
from scipy.integrate import solve_ivp
def values(x,model):
 N=(1+x/2)/(1-x/2)
 D=(1-x/2)**(-4)
 v=D if model=='binding' else D*(1-x*x/4)
 return N,D,v
def angle(e,model,zmax):
 # H=v|p|=1. Use z as independent variable, horizontal momentum px.
 def fun(z,y):
  x,p=y
  r=np.hypot(x,z);q=-e/r
  _,_,v=values(q,model)
  dv=2/(1-q/2)
  if model=='reference':dv-=q/(2*(1-q*q/4))
  pz=np.sqrt(v**(-2)-p*p)
  return [p/pz,-dv*e*x/(r**3*v*v*pz)]
 u=solve_ivp(fun,(-zmax,zmax),[1.,0.],rtol=2e-12,atol=1e-15,method='DOP853')
 assert u.success
 x,p=u.y[:,-1]
 return -np.arcsin(p*values(-e/np.hypot(x,zmax),model)[2])
for dx in [.02,.01]:
 b,r,*_=solve(1,1,dx,80)
 for m in ['binding','reference']:
  for q in [-.2,-.1,.1,.2]:
   N,D,v=values(q,m)
   B,R,*_=solve(v*v/N,D,dx,80)
   y=1 if m=='binding' else 1-q*q/4
   print(dx,m,q,B/b/N,R/r*N/v,'errors',B/b/N-1/y**2,R/r*N/v-y)
   if dx==.01: assert max(abs(B/b/N-1/y**2),abs(R/r*N/v-y))<2e-5
for m in ['binding','reference']:
 vals=[]
 for z in [10000,40000,160000]:
  a=[]
  for e in [.002,.001,.0005]:
   l=angle(-e,m,z);h=angle(e,m,z)
   a.append(np.array([(h-l)/(2*e),(h+l)/(2*e**2)]))
  t=(4*a[-1]-a[-2])/3
  print('ray',m,z,*t,'quadratic/pi',t[1]/np.pi)
  vals.append(t)
 for a,b in zip(vals,vals[1:]):
  t=(4*b-a)/3
  print("endpoint extrapolated",m,*t,t[1]/np.pi)
  assert abs(t[1]/np.pi-(3.5 if m=='binding' else 3.75))<.00001
