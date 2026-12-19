import numpy as np
obs=np.load('observed.npz')
for h in [2,1]:
 for a in ['1','.75','.5']:
  r=np.load(f'wave{a}pilot{h}.0_0.125.npz')['R'][:,0,1,:721]
  x=np.load(f'scatter{a}forecast_mixed_200_{h}.0_0.125.npz')['x'][:,0,:721]
  if h==1 and a=='1':
   for k,z in [(r,np.load('../../round902/roundtrip/pilot1.0_0.125.npz')['R'][:,0,1,:721]),(x,np.load('../../round911/transfer/forecast_mixed_200_1.0_0.125.npz')['x'][:,0,:721])]:
    print('max unit amplitude mismatch',abs(k-z).max())
    assert abs(k-z).max()<1e-9
  for lo in [480,600,660]:
   t=np.arange(lo,721)
   w,s,*d=np.polyfit(t,np.vstack([(r[1]-r[0])*1e6,(x[0]-x[1])*1e6,obs[a]]).T[t],1)[0]
   y=w-np.array(d)
   print(h,a,lo,'one way, return, observed R36',np.round([w,s,d[1]],5),'R28 R36 R42 fixed mass moving mass fixed errors',np.round(y,4),'after',np.round(y-s,4),'pass',abs(y[1]-s)<abs(y[1]))
