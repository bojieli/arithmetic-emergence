import numpy as np,sys
from pathlib import Path
sys.path.insert(0,'../../round1136/convergence')
from orders import obs,stats,calc,intervals,rc
def compare(root,second=None):
 print('comparing',root,second)
 return obs(calc(root+'/rest',70.),calc((second or root)+'/wide',70.),.5)
def same_grid(a):
 s=np.sqrt(.75)
 for minimum in [1000,3000]:
  step=int(np.ceil(minimum/s/20))*20
  worst=(-1.,);total=bad=0
  for i in range(2000,8001-step,20):
   j=np.arange(i+step,8001,20)
   e=1e6*((a[j]-a[i])/(s*(j-i))-1)
   k=abs(e).argmax();worst=max(worst,(abs(e[k]),i,j[k],e[k]))
   total+=len(j);bad+=sum(abs(e)>500)
  print('on-grid subset',minimum,worst,total,bad)
a=compare('compact')
same_grid(a[2])
for rest,other in [('../../round1140/wide/compact',None),('../../round1161/pair/compact','../../round1161/wide/compact'),('../../round1150/wide/compact',None)]:
 if Path(rest+'/rest.npz').exists() and Path((other or rest)+'/wide.npz').exists():
  b=compare(rest,other)
  print('vs R1165')
  stats(a,b,.5)
