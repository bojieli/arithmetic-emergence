from itertools import product
import numpy as np
from pathlib import Path
ref=.009208151015845567**2*np.exp(-1/49)
for folder in ['.','half']:
 a=np.array([np.loadtxt(Path(folder)/f'{i}_{j}_2.txt')[-101:] for i,j in product([1,-1],repeat=2)])
 truth=np.array([[1,1],[1,-1],[-1,1],[-1,-1]])
 m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
 w=np.sqrt(m*m+(2-2*np.cos(2*np.pi/25))/8)
 total=a[:,:,1]/ref
 other=total-a[:,:,6]/ref-a[:,:,7]/ref*w/m
 Q=a[:,:,2]/ref
 lower=np.maximum(abs(other),Q*0)
 print(folder)
 for k,word in enumerate(truth):
  print(word,'min/median/max intensity lower bound outside written x-momenta',*np.round(np.quantile(lower[k]/Q[k],[0,.5,1]),4))
  slack=Q[k]-abs(other[k])-abs(a[k,:,6]/ref)-abs(a[k,:,7]/ref)*w/m
  print('min norm residual',slack.min())
