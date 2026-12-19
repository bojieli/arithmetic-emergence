import numpy as np
for d in (100,180,280):
 prev=None
 for h in ('.2','.1','.05'):
  a=np.loadtxt(f'{d}_{h}.txt')
  t=a[:,0]
  assert np.allclose(t,np.arange(15*d+201)/10) and np.isfinite(a).all()
  b,p,m=a[:,1:].reshape(len(t),5,3).transpose(2,0,1)
  z=(p+m)/2-b
  y=(p-m)/2
  i=(t>=d)&(t<=d+20)
  amp=np.abs(z[i]).max(0)
  print(d,h,'peak',amp,'half ratios',amp[1:3]/amp[0],'pre',abs(z[t<d-8,0]).max(),'odd',abs(y[i,0]).max(),'no receiver after slow',abs(z[:,3]).max(),'slow after',abs(z[:,4]).max())
  print('thresholds',[(r,t[np.flatnonzero(abs(z[:,0])>r)[0]]) for r in [1e-10,1e-8,1e-7,1e-6] if abs(z[:,0]).max()>r])
  if prev is not None:print('delta',np.max(abs(prev-z[i,0]))/amp[0])
  prev=z[i,0]
