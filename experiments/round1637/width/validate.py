import numpy as np
u,w=np.polynomial.legendre.leggauss(32)
F=(1-u*u)**6
p=-12*u*(1-u*u)**5
N=.47915742374995507
G=N*(1-15*u*u)*F
q=N*((1-15*u*u)*p-30*u*F)
assert abs(w@G)<1e-13 and abs(w@(u*q))<1e-13
assert abs((w@(p*p))/(w@(q*q))-1)<1e-13
print('third moment ratio',w@(u**3*q)/(w@(u**3*p)))
c=np.sqrt(.95)/1.75
for h in [1,.5]:
 r=np.arange(0,2800,h);u=(r/c-2000)/288
 b=np.maximum(0,1-u*u)
 P=288*b**6;V=-12*u*b**5
 Q=N*(1-15*u*u)*P;R=N*((1-15*u*u)*V-30*u*b**6)
 def energy(x,y):return np.sum(y*y)+np.sum((c*np.diff(x)/h)**2)
 ratio=energy(Q,R)/energy(P,V)
 assert abs(ratio-1)<1e-4
 print('spacing',h,'energy ratio',ratio)
