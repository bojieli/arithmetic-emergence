from inverse import *
from scipy.interpolate import PchipInterpolator
root=Path('../../round1109/isolation/compact')
d=np.load('controlled359.npz')
group=cases[0][:-1]+cases[1][:-1]
tables={'REST':average(['symr','tr']),'MEAN':average(group),'GRAPH':(d['x'],d['y']),'SINGLE':get('symr'),'BASE':get('rest')}
for n in ['rest','native','matched','axial']:
 if not (root/(n+'.npz')).exists():
  print('pending',n);continue
 data=np.load(root/(n+'.npz'))
 a=data['nominal']
 p=-np.unwrap(np.arctan2(a[:,1],a[:,0]));p=p[2000:]-p[0]
 t=np.arange(2000,8001)*np.sqrt(1-data['params'][3]**2)
 for key,(x,y) in tables.items():
  ok=(p>=x[0])&(p<=x[-1])
  u=np.interp(p[ok],x,y);times=t[ok]
  lo,hi=0,10000
  for _ in range(35):
   mid=(lo+hi)/2
   if check(u,times,mid)>0:lo=mid
   else:hi=mid
  assert hi<10000
  print(n,key,sum(ok),np.where(ok)[0][0]+2000,np.where(ok)[0][-1]+2000,hi)
