from glob import glob
import numpy as np
for path in sorted(glob('r*.dat')):
 z=np.fromfile(path[:-4]+'.bin').reshape(6401,4,5,5,3)
 r=int(path[1]);x=np.fft.fft(z,axis=3)/5
 for k in [2,3]:
  a=x[k*1600:(k+1)*1600]
  w=np.hanning(len(a));w/=np.sqrt((w*w).mean())
  y=np.fft.fft(a*w[:,None,None,None,None],axis=0)/len(a)
  om=-np.fft.fftfreq(len(a),.5)*2*np.pi
  peak=om[abs(y[:,0,:,r,0]).max(axis=1).argmax()]
  for j in [1,2,3]:
   for h in [1,2]:
    spec=-2*(y[:,j,:,h,1]*y[:,j,:,h,2].conj()).real.mean(axis=1)*4*np.pi*((j+1)*40)**2
    i=np.argmax(spec)
    print(path,k,(j+1)*40,h,*['%.8g'%v for v in [peak,om[i],spec[i],spec.sum(),spec[abs(om-(peak if h==r else (-2 if r==2 else 2)*peak))<.021].sum()]])
