"""Independent smooth radial and angular quadrature at maximal path displacement."""
import numpy as np
import sys
sys.path.insert(0,'../../round1230/bound')
from full import *
from scipy.special import roots_legendre
def interaction(t,beta,m,n):
 x,w=roots_legendre(n);r=(x+1)/2
 prob=np.outer(w*(24*r*r-36*r**3+12*r**5),w)/4
 d=(2*R/c)*r
 h=beta*t
 y=np.sqrt(h*h+d[:,None]**2+2*h*np.outer(d,x))
 j=np.sqrt(t*t-y*y)
 z=m*j
 g=3/(4*z)
 B=np.sqrt(2/(np.pi*z*(1-3/(4*z*z))))*(np.sqrt(1+g*g)+g)
 A=m*m*R**3/(3*c**3*j*j)*B*(t+y)
 return np.sqrt(np.sum(prob*A*A))
for line in open('proof.log'):
 if not line.startswith('.'):continue
 fields=line.replace('[','').replace(']','').split()
 beta,T,w=map(float,fields[:3])
 m=m1 if float(fields[3])>.4 else mc
 q=interaction(T,beta,m,32)
 p=interaction(T/2,beta,m,32) if w<.5 else 0
 assert abs(q-interaction(T,beta,m,48))<1e-10
 assert q<float(fields[6]) and (not p or p<float(fields[9]))
 v=w*(1+q);u=1-2*w
 y=(v+u+np.sqrt((v-u)**2+8*p*p*w*u))/2
 print(beta,T,m,q,p,y)
