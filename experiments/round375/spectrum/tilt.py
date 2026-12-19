import numpy as np
def tilt(f,t,p):
 n=len(f);U=np.roll(np.eye(n),1,axis=1)
 a=2-2*np.cos(2*np.pi*(np.array(f)+np.arange(n)[:,None])/n+p)
 return np.linalg.eigvalsh(a[...,None]*np.eye(n)+t*(2*np.eye(n)-U-U.T))[:,0]
for n in [6,8,10,12,14,16]:
 f=np.array([i if i%2==0 else (i+2)%n for i in range(n)])
 z=np.pi*((np.roll(f,-1)-f)%n)/n
 g=-np.cos(z)/(4*np.sin(z)**3)
 pred=-((g-np.roll(g,1))[np.argsort(f)[(-np.arange(n))%n]])
 for t in [.001,.00025]:
  eps=1.e-5
  slope=(tilt(f,t,eps)-tilt(f,t,-eps))/(2*eps*t*t)
  control=np.ptp(tilt(np.arange(n),t,eps))
  print('tilt',n,t,np.ptp(pred),np.ptp(slope),np.max(abs(pred-slope))/np.ptp(pred),control)
