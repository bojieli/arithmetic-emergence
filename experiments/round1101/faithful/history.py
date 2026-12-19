from itertools import product
import numpy as np
from pathlib import Path
ref=.009208151015845567**2*np.exp(-1/49)
for folder in ['.','half']:
 a=np.array([np.loadtxt(Path(folder)/f'{i}_{j}_2.txt') for i,j in product([1,-1],repeat=2)])
 truth=np.array([[1,1],[1,-1],[-1,1],[-1,-1]])
 e=a[:,:,5]/a[:,0:1,4]
 s=a[:,:,6:]/ref
 y=a[:,:,1]/a[:,:,2]
 print(folder,'0..10k 10k..20k 20k..30k 30k..40k')
 for lo in range(0,400,100):
  w=s[:,lo:lo+101]
  v=y[:,lo:lo+101]
  ind=np.all(w*truth[:,None,:]>.1,axis=2)
  par=((abs(v)-.5)*np.prod(truth,axis=1)[:,None]>0)
  bit1=w[:,:,1]*truth[:,1:2]>.1
  joint=(a[:,lo:lo+101,2]>.1*ref)&par&bit1
  same=v[[0,3]]
  opp=v[[1,2]]
  print(lo*100,'ind success',ind.sum(1),'joint',joint.sum(1),'minimum all/maximum counter',round(abs(same).min(),4),round(abs(opp).max(),4),'E100min',round(e[:,lo:lo+101].min(),4))
 print('mag contrast',np.median(abs(s[:,300:]),axis=1))
 print('late average cross-response matrix')
 A=np.column_stack((np.ones(4),truth,np.prod(truth,axis=1)))
 print(A.T@s[:,300:].mean(1)/4)
