import numpy as np
def rate(a,b,v,C):
 beta=v/a;g=1/np.sqrt(1-beta**2)
 A=(1+1/g)/2;rho=g*A*A
 t=rho**2/(a*a*b**4)*(1-2*(b*b-a*a)*g*g*beta*beta/(3*b*b))
 t0=1/(a*a*b**4)
 E=a*a*(1-beta*beta/3)-2*A*A/b**2*np.arctanh(v/b)/(v/b)
 E0=a*a-2/b**2
 return -3*(t-t0)+C*(E-E0+t-t0)
def measure(v,dv0,dvc,C):
 step=.000001
 slope=lambda x,y,d:(rate(1+step*x,1+step*y,v+step*d,C)-rate(1-step*x,1-step*y,v-step*d,C))/(2*step)
 k=v*v/(1-v*v)*4
 u=slope(0,1,dv0)/k;q=slope(1,0,dvc)/k
 print(v,dv0,dvc,C,*['%.6g'%z for z in [u,q,u-1,q+1,u+q]])
print('v dv_db dv_da C neutral charged extra0 extrach sum normalized by 4Tβ²γ²')
for v,p,q in ((.01,0.,.02),(.235,.006,.457),(.435,.013,.757),(.442,.003,.777)):
 for C in [3.,1.98295]:
  measure(v,p,q,C);measure(v,0.,0.,C)
