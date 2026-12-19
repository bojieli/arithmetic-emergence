# Unit mesh scattering from finite layer for monochromatic free wave, including Verlet dispersion
import numpy as np
from scipy.linalg import solve_banded
def reflect(L,c,k,W=.8178,dt=.05):
 # Real propagating q_n=e^(ikn), decaying complement q_n=e^(an) at left
 s=4*np.sin(k/2)**2
 a=np.arccosh(1+(12+s)/2)
 coeff=np.array([-1,16,-30,16,-1])/12
 damp=c*(np.arange(L)/L)**3
 diag=s+s*s/12+2j/dt**2*np.sin(W*dt)*np.tanh(damp*dt/2)
 M=np.zeros((5,L),complex);b=np.zeros(L,complex)
 free=lambda j:np.exp(1j*k*j)
 modes=lambda j:np.array([np.exp(-1j*k*j),np.exp(a*j)])
 inv=np.linalg.inv(np.array([modes(0),modes(1)]))
 for j in range(-2,3):
  ids=np.arange(max(0,-j),min(L,L-j))
  M[2-j,ids+j]+=coeff[j+2]
 for i,j in [(0,-2),(0,-1),(1,-1)]:
  ghost=modes(j)@inv
  M[2+i-np.arange(2),np.arange(2)]+=coeff[j-i+2]*ghost
  b[i]-=coeff[j-i+2]*(free(j)-ghost@[free(0),free(1)])
 M[2]+=diag
 x=solve_banded((2,2),M,b)
 B,C=inv@(x[:2]-[free(0),free(1)])
 return abs(B)**2
for k in [.0157,.03,.04,.05,.06,.1,.15,.4]:
 print(k,*('%.5g'%reflect(L,c,k) for L,c in [(200,.5),(1400,.01),(2800,.005),(200,0)]))
