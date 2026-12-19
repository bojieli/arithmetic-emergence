import numpy as np,sys
sys.path.insert(0,'../../round600/abelian')
from bands import make
M,C=make(1)
q=np.arange(125).reshape(5,5,5).transpose(1,0,2).ravel()
M=M[q][:,q];C=C[q][:,q]
U=np.load('../../round602/abelian/map.npy')
for trial in (1,2):
 phase=np.ones((5,1,5),complex)
 rng=np.random.default_rng(605)
 for k in [1,2]:
  phase[:,0,k]=np.exp(1j*(np.pi*k/5 if trial==1 else rng.uniform(0,2*np.pi,5)))
  phase[(-np.arange(5))%5,0,-k]=phase[:,0,k].conj()
 f=np.fft.fftn(U.reshape(5,5,5,125),axes=(0,2))
 V=np.fft.ifftn(f*phase[...,None],axes=(0,2)).reshape(125,125)
 assert np.max(abs(V.imag))<1e-12
 V=V.real
 for err in (C@V-V@M,V.T@V-np.eye(125),V@np.ones(125)-1):
  print(trial,np.max(abs(err)));assert np.max(abs(err))<1.e-12
 np.save(f'map{trial}.npy',V)
