"""Independent high-precision collinear gap in physical frequency units."""
from decimal import Decimal as D,getcontext
getcontext().prec=60
def sin(x):
 s=u=x
 for j in range(1,24):
  u=-u*x*x/(2*j*(2*j+1));s+=u
 return s
def arcsin(x):
 s=u=x
 for j in range(1,32):
  u=u*x*x*(2*j-1)**2/(2*j*(2*j+1));s+=u
 return s
K=D('.20890894205034952')
E=1+(D('84.79318771573914').ln()-4)/125
m=2+E+1/E
c=((1+K)*m*(m-2)/8).sqrt()
beta=((-2*m-(m-2)*(m+2))/(2*m*(m-2))+m*(m-2)/6)/25
def gap(n,variant,power=None,dim=1):
 h=D('.8')/n;k=K/n**2;J=1+K-k
 b=beta*(J+k/25)**2/J
 a=D(1)/12+k/(7500*J)-b
 l6=d6=e6=D(0)
 if variant=='sixth':
  q0=2*m*(m-2);q1=-2*m-(m-2)*(m+2)
  ct=(2*m/q0+q1/6+q0*q0/90)/625
  z=(2*beta*beta-ct)*(J+k/25)**3/J
  l6=5*a/12-D(1)/360-k/(360*5**6*J)+z
  d6=5*b/12-3*z;e6=2*z
 elif variant!='mixed':b=D(0)
 if variant=='base':a=D(0)
 def freq(v):
  y=[u/(c*n) for u in v]+[D(0)]*(3-len(v));s=[sin(u)**2 for u in y]
  l=sum(4*(k*sin(u/10)**2+J*sin(u/2)**2*(1+a*z-b*(sum(s)-z)+4*l6*sin(u/2)**2*z-d6*(s[j-1]**2+s[j-2]**2)+e6*s[j-1]*s[j-2]))for j,(u,z)in enumerate(zip(y,s)))
  t=l/25;f=D('.02')*(m-2-t)*(2*m-(m+2)*t+t*t)
  return 2*arcsin((l*f/2).sqrt())/h
 if power is None:
  p=[D('.6')/D(dim).sqrt()]*dim;v=[D('.4')/D(dim).sqrt()]*dim
 else:
  t=D('.2')/D(n)**D(str(power))
  p=[D('.6')*sin(t),D('.6')*(1-2*sin(t/2)**2)];v=[D(0),D('.4')]
 w=freq([u+y for u,y in zip(p,v)]);z=freq(p)+freq(v)
 return float(sin(h*w)/(h*w)*4*sin(h*(w+z)/2)*sin(h*(w-z)/2)/h**2)
