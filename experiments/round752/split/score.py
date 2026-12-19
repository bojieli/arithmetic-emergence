import numpy as np
from pathlib import Path
c=.712768189823743
pred=.407*.5*c*np.sqrt(.75)/2
for law in ('uniform','tour'):
 for g in ['.0003','.00015']:
  paths=[Path(f'{law}_boost_{s}{g}_.04.txt') for s in ('','-')]
  if not all(p.exists() for p in paths):continue
  a,b=map(np.loadtxt,paths)
  assert a.shape==b.shape==(241,6) and np.isfinite(a+b).all()
  for start in (60,120):
   q=np.polyfit(a[start:,0],(a-b)[start:,4:]/(2*float(g)),2)[0]
   terms=np.array([q[1],q[0]-q[1]])
   print(law,g,start,'fixed path',terms,'target',pred,'relative errors',terms/pred-1,'pass',np.max(abs(terms/pred-1))<.05)
