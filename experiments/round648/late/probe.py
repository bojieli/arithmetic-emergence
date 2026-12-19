import numpy as np
d=np.memmap('/public-tools/r644/mixed_1e-05_1_.05.raw',dtype=float,mode='r',shape=(700000,125))
for t in (40000,600000,800000,900000,1000000,1100000,1200000,1300000):
 a=d[t//2:t//2+20000]
 f=np.arange(len(a)//2+1)*np.pi/len(a)
 def peek(u):
  X=np.fft.rfft(u*np.hanning(len(u))[:,None],axis=0)*2/len(u)
  s=np.linalg.norm(X,axis=1)
  i=np.flatnonzero((s[1:-1]>s[:-2])&(s[1:-1]>s[2:]))+1
  j=i[np.argsort(-s[i])[:5]]
  return ' '.join('%.6g/%.4g'%(f[k],s[k]) for k in j)
 print(t,a.mean(),a.std(),peek(a),peek(np.mean((a+1)**2,axis=1,keepdims=True)))
