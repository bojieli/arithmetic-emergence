import numpy as np
from scipy.integrate import quad
def test(k):
 # m=1−a(L²+r²)^(-1/2) + epsilon exp(−r²) cos(k t)
 a=.3
 eps=.01
 def f0(r):return 3*a/(1+r*r)**2.5
 def f1(r):return eps*(4*r*r-6+k*k)*np.exp(-r*r)
 def measure(g):return quad(g,0,np.inf,epsabs=1e-13,epsrel=1e-13)[0]
 shell=measure(lambda r:4*np.pi*r*r*f1(r)*np.sinc(k*r/np.pi))
 shift=-measure(lambda r:r*f1(r)*np.cos(k*r))
 print(k,'signed shell',shell,'retarded shift',shift,'phase amplitude',eps,'DC charge',measure(lambda r:4*np.pi*r*r*f0(r)))
 assert abs(shell)<1e-11 and abs(shift-eps)<1e-11
for k in [1,2]:test(k)
