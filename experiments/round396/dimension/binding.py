import numpy as np
from numpy.polynomial.legendre import leggauss
from math import pi
# Positive quotient verified by positive.py
P=[55520,192512,658688,962560,1093120,4587520,7827456,98304,-2703360,21626880,43253760,30277632,7569408]
def symbol(k):
 c=np.cos(k)
 v=4*np.sin(2.5*k)**2
 return (2*np.sin(k/2)**2)**4*np.polynomial.polynomial.polyval(c,P)/312500+v/25+v*v/300
def test(sigma,d,n):
 # Integral dt [integral dk/(2pi) exp(-sigma² k² - t L(k))]^d
 # y=sigma/sqrt(sigma²+t), p=k sigma/y
 x,w=leggauss(n)
 y=(1+x[:,None])/2
 p=10*x
 k=p*y/sigma
 t=sigma**2*(1/y**2-1)
 I=((np.exp(-(p*y)**2-t*symbol(k))*(10*w/(2*pi))).sum(1))
 B=2*sigma**(2-d)*np.dot(w/2,I**d*y[:,0]**(d-3))
 C=2*sigma**(2-d)/(d-2)/(4*pi)**(d/2)
 # Gradient-only dispersion. The leading single-band result uses d/(4 sigma²).
 A=d*np.dot(w*np.exp(-p*p),symbol(p/(sigma*np.sqrt(2))))/np.dot(w,np.exp(-p*p))
 return np.array([A,B,A/B,B/C])
for d in range(3,6):
 for sigma in [12,24,48,96,192]:
    a,b=test(sigma,d,128),test(sigma,d,192)
    assert max(abs(a/b-1))<1e-9
    print(d,sigma,*b)
# Check the infrared divergence with an explicit lower cutoff using the leading continuum symbol.
for L in [100,1000,10000,100000]:
 from scipy.special import exp1
 print('D2 sigma=12 cutoff',1/L,'susceptibility',exp1((12/L)**2)/(4*pi))
