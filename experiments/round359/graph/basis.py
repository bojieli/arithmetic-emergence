import numpy as np, math
from fractions import Fraction
from math import prod,pi
from cmath import exp
w=[float(prod((Fraction(1,5)-j)/(i-j)for j in range(-3,4)if i!=j))for i in range(-3,4)]
K=.20890894205034952
B=1+K
for L in (10,20,30):
 A=[];S=[];V=[]
 for j in range(L):
  p=j*2*pi/L
  A.append(sum(x*exp(1j*(1-5*i)*p)for i,x in zip(range(-3,4),w)))
  T=4*math.sin(2.5*p)**2
  S.append(B*(T+T*T/12+T**3/90))
 for i in range(L//5):
  for j in range(L):
   M=np.diag([4-2*(A[j]*exp(2j*pi*a/5)).real for a in range(5)]).astype(complex)
   for a in range(5):
    M[a,(a+1)%5]=-A[i]
    M[(a+1)%5,a]=-A[i].conjugate()
   vals,vec=np.linalg.eigh(M)
   for d in range(5):
    V.append(S[i]+S[j]+K*vals[d])
    for t in range(5):
     z=vec[t,d]*exp(2j*pi*i*t/L)
     V.extend([z.real,z.imag])
 np.array([v+2*K*(1-t.real)for v,t in zip(S,A)]+V,dtype='float64').tofile('axes%d.bin'%L)
