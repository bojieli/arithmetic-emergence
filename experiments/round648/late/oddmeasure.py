import numpy as np
d=np.memmap('/public-tools/r644/mixed_1e-05_1_.05.raw',dtype=float,mode='r',shape=(700000,25,5))
i=np.arange(25);inv=5*((-(i//5))%5)+(-i%5)
for j in range(0,len(d),4000):
 a=d[j:j+4000].mean(2)
 y=(a-a[:,inv])/2
 z=np.fft.rfft(y*np.hanning(len(a))[:,None],axis=0)*2/len(a)
 f=np.arange(len(z))*np.pi/len(a)
 p=np.linalg.norm(z,axis=1)
 ix=np.flatnonzero((p[1:-1]>p[:-2])&(p[1:-1]>p[2:]))+1
 ix=ix[(f[ix]>.385)&(f[ix]<.414)]
 if len(ix)<2:continue
 k=ix[np.argsort(-p[ix])[:2]]
 k=np.sort(k)
 out=[]
 for l in k:
  delta=.5*(p[l-1]-p[l+1])/(p[l-1]-2*p[l]+p[l+1])
  out.extend([(l+delta)*np.pi/len(a),np.sqrt(np.sum(p[l-3:l+4]**2)/1.5)])
 print(j*2+4000,*out)
