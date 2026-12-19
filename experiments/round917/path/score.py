import numpy as np
obs=np.load('../../round915/strength/observed.npz')
for h in [2,1]:
 for a,tag in [('1','full'),('.75','three'),('.5','half')]:
  p=np.load(f'path{a}_{h}.0_0.125.npz')['x'][:,:,:721]
  y=obs[a];d=y[3]-y[1]
  x=np.array([np.loadtxt(f'../../round840/source/{tag}_{q}200_.04_720_2.txt').reshape(721,2,3,10)[:,0,1,3] for q in ['ww','mw']])
  print(h,a,'centroid end observed predicted RMS',x[:,-1],p[:,0,-1],np.mean((x-p[:,0])**2,axis=1)**.5)
  b=(p[0,1:]-p[1,1:])*1e6
  for lo in [480,600,660]:
   t=np.arange(lo,721)
   v=np.polyfit(t,np.vstack((d,b,b.sum(0),d-b.sum(0))).T[t],1)[0]
   print(lo,'fixed minus moving, dipole, curvature, total, remaining',np.round(v,5))
