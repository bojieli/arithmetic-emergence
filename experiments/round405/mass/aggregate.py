import numpy as np
from pathlib import Path
from glob import glob
from scipy.integrate import simpson
for step in ['.2','.1']:
 d=np.array([line.split()[1:] for line in Path('aligned.txt').read_text().splitlines() if '_'+step+'.dat' in line],float)
 assert len(d)==108
 for w in [320,160]:
  a=d[(d[:,2]-d[:,1])==w]
  print(step,w,'maxAbs',abs(a[:,6:11+1]).max(axis=0),'rawfail',sum(abs(a[:,4]-1)>.01),'correctedfail',sum(abs(a[:,6])>.01),'count',len(a))
  print('worst',a[np.argmax(abs(a[:,6]))])
 budgets=[]
 for f in sorted(glob('r*_'+step+'.dat')):
  x=np.loadtxt(f).reshape(1281,3,11)
  e0=x[0,2,2]+x[0,2,4]**2/(8*np.pi*160)
  for a,b in [(320,480),(480,640),(320,640)]:
   y=x[2*a:2*b+1]
   budgets.extend((simpson(y[:,:,2]-y[:,:,7]-y[:,:,8],dx=.5,axis=0)-(y[-1,:,3]-y[0,:,3]))/(b-a)/e0)
 print('dilation residual',np.max(np.abs(budgets)))
