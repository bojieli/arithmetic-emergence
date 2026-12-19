from math import cos,log,tau
K=.20890894205034952
e=1+.04*(.2*log(84.79318771573914)-.8)
Z=(1+1/e)**2/4
L=Z*(1+e**2)/2
U=Z*(1+e**3)/2
B=.2
def pred(m,k,g,t,corr=False):
 T=(t/10)**6
 a=g*U*B**2*L**2/180
 b=g**3*U**3*B**4/480
 c=g*U*B**2/60*(L**2/3+g*g*U**2*(B**2/12-3*B**4/32*(1+e**5)/(1+e**3)))
 return T*K**3*((a+b)*4*(cos(tau/m)-cos(tau*k/m))-(2*c if corr and (3*k)%m==0 else 0))
