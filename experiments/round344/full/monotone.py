from certify import *
from graph import graph,polynomial,spectrum,coefs,law,branches,points
from speed import speed
from math import pi
l=F('24.43');x=t*(1/l)
f=(1-x)**2*(1+x*(2-2*bt*l)+x**2*(3-4*bt*l+3*(2*bt*bt-ct)*l*l))+x**3*F('.04')
M=P([0]+[v/i for i,v in enumerate(f.c,1)])
for i in range(4):
 z=M.c[i]-L.c[i]
 assert z.l<=0<=z.h
confirm('strict_slope',f-F('.038'),0,l,0,24)
confirm('below_checker',P(F('14.32'))-M,0,l)
u=M*F(1,25)
z=1-u*(P(m-2)-u)*(2-u)*(P(m)-u)*F(1,2)
confirm('temporal_monotone',(1-z*z)*Q0-z.d()**2*t*100,0,l,4,6)
coefs[3:]=[float((v.l+v.h)/2)for v in M.c[4:]]
print('coefficients',coefs,'max_L',law(float(l)))
for n in [1,4,16,64]:
 err=0.
 for p in points:
  Y=graph(n,p)
  v,w=spectrum(polynomial(Y))
  u=sorted(law(y)for y,_,_ in branches(n,p))
  err=max(err,w,max(abs(a-b)for a,b in zip(u,v)))
 print('spectrum',n,err)
 assert err<1e-10
for line in list(open('crossing.txt'))[1:]:
 n,r,q=map(float,line.split()[:3])
 y=[a[2]for a in speed(n,(q,)*3)if a[0]==r]
 print('old_crossing',n,r,law(y[0]),law(y[-1]),law(y[-1])-law(y[0]))
 assert law(y[-1])-law(y[0])>.038*(y[-1]-y[0])
