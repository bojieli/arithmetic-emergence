from math import *
eta=1+.04*(.2*log(84.79318771573914)-.8)
K=.20890894205034952;k=K/64;j=1+K-k
gap=.5*(5-sqrt(5))
def law(p):
 L=k*(gap+2-2*cos(p))+2*j*(1-cos(5*p))
 A=1+eta-.04*L;B=1+1/eta-.04*L
 t=1+.5*((A*B)**2-(A+B)**2)
 v=.01*(A*B-2)*(A+B)*(2*k*sin(p)+10*j*sin(5*p))/sqrt(1-t*t)
 return (v,acos(t)*10,p)
print('maximum',max(law(pi*n/100000) for n in range(100001)))
for q in [0,1,2]:
 for p in [0,.1,.25,.5,1,2,4]:
  v,w,_=law(q*tau/5+p*.025)
  print(q,p,v,w)
