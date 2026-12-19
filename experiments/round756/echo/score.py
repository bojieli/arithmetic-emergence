import numpy as np
from pathlib import Path
from init import c
Q=.8879636367810232
def get(law,job,h):
 a=np.loadtxt(f'{law}_{job}_{h}_520_2.txt')
 assert np.isfinite(a).all()
 y=a[a[:,2]==36].reshape(521,-1,8)
 assert np.array_equal(y[:,0,0],np.arange(521))
 return y
for law,h in [('tour','.08'),('tour','.04'),('uniform','.04')]:
 times=[]
 for D in [200,240]:
  try:pair,single=get(law,f'pair{D}',h),get(law,'iso',h)
  except FileNotFoundError:continue
  u=(single[:,:,7]-pair[:,:,7])/(c*Q/D)
  assert abs(u[0]).max()<1e-10
  obs=[]
  for z in [.1,.5,.75,.9]:
   hit=np.all(np.lib.stride_tricks.sliding_window_view(u,3,axis=0)>z,axis=2)
   obs.append([np.argmax(q) if q.any() else np.nan for q in hit.T])
  times.append(np.array(obs));print("second crossing",np.array(obs[2]),"predicted",(D+88)/c,"pass",np.all(abs(np.array(obs[2])-(D+88)/c)<22))
  early=abs(u[np.arange(521)<(D-96)/c-12]).max()
  late=u[486:].mean(0)
  def slope(a):return np.polyfit(np.arange(486,521),a[486:,:,6],1)[0]
  print(law,h,D,'thresholds',obs,'early',early,'late',late,'pass',early<.01 and np.all(abs(late-1)<.15),'phase',slope(pair)/slope(single)-1,'closure',np.diff(pair[0,:,3]-pair[-1,:,3])[0])
  np.savetxt(f'{law}_{D}_{h}.csv',np.column_stack([np.arange(521),u]),delimiter=',')
 if len(times)==2:
  delta=times[1]-times[0]
  print('delay',delta,'expected',40/c,'pass',np.all(abs(delta[2]-40/c)<5))
