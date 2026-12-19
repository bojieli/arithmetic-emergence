import numpy as np,glob,os,sys
for f in sorted(glob.glob('*_2100_*.npz')+glob.glob('*_1500_*.npz')):
 out=f.replace('.npz','.trace.npz')
 if f.endswith('.trace.npz') or os.path.exists(out):continue
 d=np.load(f);W=d['W'];z=d['z'];h=z[1]-z[0]
 i=np.arange(len(W));I=np.empty((len(W),len(z)))
 for lo in range(0,len(W),50):I[lo:lo+50]=(abs(W[lo:lo+50])**2).sum(1)
 j=I.argmax(1);l,m,r=I[i,j-1],I[i,j],I[i,j+1]
 peak=z[j]+.5*h*(l-r)/(l-2*m+r)
 centroid=I@z/I.sum(1)
 def sample(x):
  q=np.searchsorted(z,x)-1
  y=(x-z[q])/h
  result=0
  for a in range(-3,5):
   fac=np.prod([(y-b)/(a-b) for b in range(-3,5) if b!=a],axis=0)
   result=result+W[i,:,q+a]*fac[:,None]
  return result
 def read(x):
  w=sample(x)
  amp=np.linalg.norm(w,axis=1)
  phase=np.r_[0,np.angle((w[1:]*w[:-1].conj()).sum(1)).cumsum()]
  return amp,phase
 amp,phase=read(peak);ac,pc=read(centroid)
 np.savez(out,peak=peak,centroid=centroid,amp=amp,phase=phase,ac=ac,pc=pc)
 print(out,flush=True)
 del W
