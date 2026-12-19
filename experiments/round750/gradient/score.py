import numpy as np
from pathlib import Path
c=.712768189823743
g=.0003
for h in ('.04','.02'):
 for law in ('uniform','tour'):
  for mode,beta in [('rest',0),('boost',.5)]:
   stems=[f'{law}_{mode}_{s}_{h}' for s in ['.0003','-.0003']]
   if not all(Path(f+'.txt').exists() for f in stems):continue
   a,b=[np.loadtxt(f+'.txt') for f in stems]
   assert a.shape==b.shape==(241,5) and np.isfinite(a+b).all() and np.all(a[:,0]==b[:,0])
   d=(a-b)/(2*g)
   m=np.array([np.loadtxt(f+'.log',usecols=(1,2,3,4,5)) for f in stems])
   print('ball rms',h,law,mode,m[:,1,3:]/m[:,0,3:])
   for start in (60,120):
    q=np.polyfit(a[start:,0],d[start:,[1,4]],2)[0]
    acc=2*q[0];pred=-c*c*(1-beta**2)
    clock=.407*.5*c*np.sqrt(.75)
    print('fit',h,law,mode,start,'acc',acc,pred,'phase',q[1],clock*(beta>0),'relative errors',acc/pred-1,q[1]/clock-(beta>0))
