"""Point spectral mass in each reduced magnetic character, with multiplicities."""
from math import gcd,tau,cos
from array import array
from cmath import exp
import sys
sys.path.insert(0,'../../round117/species')
from eig import solve,put
K=.20890894205034952;k=K/64;J=1+K-k
for weak in [1,0]:
 for n in range(1,61):
  if 60%n:continue
  period=60//n
  for b in range(n//2+1):
   if gcd(n,b)!=1:continue
   for i in range(period//2+1):
    for j in range(period//2+1):
     x,y=tau*i/60,tau*j/60
     A=array('d',[0.])*(2*n*n)
     for z in range(n):
      for s,w in ((1,k*weak),(5,J)):
       put(A,n,z,z,w*(4-2*cos(s*(x-tau*b*z/n))))
       for step in (-s,s):
        put(A,n,z,(z+step)%n,-w*exp(1j*step*y))
     def mult(i,p):return 1 if i==0 or 2*i==p else 2
     weight=n*mult(i,period)*mult(j,period)*mult(b,n)
     for v in solve(A,n)[0]:
      assert v>=-1e-12
      print(weak,n,weight,max(0.,v))
