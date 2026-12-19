import sys,math,cmath
sys.path.insert(0,'../../round117/species')
from eig import harper
L=M=0
L,M=map(int,sys.argv[1:3])
chi=[1]+[(math.sqrt(5)-1)/4]*4
norm=sum(x*x for x in chi)
for i in range(-M,M+1):
 x=i*math.tau/L*.025
 ax=sum(math.cos(x*a) for a in range(-2,3))/5
 for j in range(-M,M+1):
  y=j*math.tau/L*.025
  tv,basis=harper(-2,y,x)
  for t,v in zip(tv,basis):
   ci=sum(u.conjugate()*z for u,z in zip(v,chi))
   cy=sum(chi[j]*v[j]*cmath.exp(1j*y*j) for j in range(-2,3))
   val=ci*cy*ax/norm
   if '--strict' in sys.argv: print(t,val.real,val.imag,abs(ci)**2/norm)
   else:print(t,val.real,val.imag)
