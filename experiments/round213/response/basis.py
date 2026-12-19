"""Planar magnetic bands for the source spectral measure."""
from math import pi,tau,cos,sin
from array import array
import cmath,sys
sys.path.insert(0,'../../round117/species')
from eig import put,solve
K=.20890894205034952
k=K/64
J=1+K-k
for L in (10,20,40,80,160,320):
 for char in (0,1,2):
  n=5 if char else 1
  for i in range(L//n+1):
   x=pi*i/L
   for j in range(L//(2*n)+1):
    y=tau*j/L
    if not char:t=[4-2*cos(x)-2*cos(y)]
    else:
     a=array('d',[0.])*(2*n*n)
     for h in range(n):
      put(a,n,h,h,4-2*cos(x-tau*char*h/5))
      for s in (-1,1):put(a,n,h,(h+s)%n,-cmath.exp(1j*s*y))
     t=solve(a,n)[0]
    weight=n*(1 if i==0 or i==L//n else 2)*(1 if j==0 or j==L//(2*n) else 2)/(2*L*L)
    shift=4*J*(sin(2.5*x)**2+sin(2.5*y)**2)
    for v in t: print(L,char,i%2,k*v+shift,weight)
