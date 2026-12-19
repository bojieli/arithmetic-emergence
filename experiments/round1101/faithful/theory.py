# Exact decomposition for addition of two ideal free carriers
import numpy as np
from scipy.special import spherical_jn
from pathlib import Path
m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
m1=np.sqrt(m*m+(2-2*np.cos(2*np.pi/25))/8)
A=.009208151015845567
W=70;r=10
ref=A*A*np.exp(-1/49)
x,y=np.unravel_index(np.arange(125),(25,5))
def proj(u,k):
 return (u*np.exp(-2j*np.pi*(k*x/25+y/5))).mean()
def verify():
 freqs=[m,m1]
 for k,w in enumerate(freqs):
  phase=np.exp(2j*np.pi*(k*x/25+y/5)).reshape(25,5)
  L=(4*phase-sum(np.roll(phase,d,a) for d in [-1,1] for a in [0,1]))/8
  assert max(abs(L-w*w*phase).ravel())<1.e-13
for i,j in [(1,1),(1,-1)]:
 data=np.loadtxt(f'{i}_{j}_1.txt')
 init=np.fromfile(f'{i}_{j}.bin').reshape(4,125)
 q,v=init[:2]+init[2:]
 xi=np.linspace(0,10,4001)
 g=xi**2*np.exp(-xi**2/2)
 g=g/g.sum()*spherical_jn(0,xi*r/W)
 for k,w in enumerate([m,m1]):
  omega=np.sqrt((xi/W)**2+w*w)
  c=np.cos(data[:,0:1]*omega)@g
  s=np.sin(data[:,0:1]*omega)@(g/omega)
  t=-np.sin(data[:,0:1]*omega)@(g*omega)
  Q=proj(q,k)*A; P=proj(v,k)*m*A
  a=c*Q+s*P;b=t*Q+c*P
  model=-4*np.imag(a.conj()*b)/(w*ref)
  gap=abs(model-data[:,6+k]/ref)
  print(i,j,k,'free max abs diff through t=10000 and t=40000',max(gap[:101]),max(gap),'late exact median',np.median(model[-101:]),'max late magnitude',max(abs(model[-101:])))
verify()
