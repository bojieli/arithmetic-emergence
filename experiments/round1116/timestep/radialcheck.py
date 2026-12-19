import numpy as np
from free import sample
from free_score import signal,phase
from score import *
R=Path('../../round1103/moving/compact')
def prior(v):
 a=np.load(R/('freem.npz' if v else 'freer.npz'))['nominal']
 return a[:,0]+1j*a[:,1]
def check(a,b):
 return np.array([np.linalg.norm(a-b)/np.linalg.norm(b),max(abs(phase(a)-phase(b))),1e6*(fit(phase(a))/fit(phase(b))-1)])
for v in (0,.2):
 a=sample(v,1,.1,n=1350,N=510,axial=False)
 print('uncontracted GPU comparison rel RMS field, max phase error, slope ppm',v,check(a[1],prior(v)))
for v in (0,.2,.3):
 for h,dt in ((0,0),(1,.1),(1,.05),(.5,0)):
  a=signal(h,dt,v)
  b=sample(v,h,dt,n=2040 if h==.5 else 1350,N=510)
  print('convergence',v,h,dt,'rel RMS, max phase, slope ppm',check(a[1],b[1]))
