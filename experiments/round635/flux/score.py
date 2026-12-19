import glob,numpy as np
for f in sorted(glob.glob('*_1e*.txt')):
 a=np.loadtxt(f);b=np.loadtxt('../../round629/boundary/'+f)
 assert np.max(abs(a[:,:11]-b[:len(a)]))==0 and a.shape[1]==12
 e=a[40,6];x=(e-a[40:,6])/e;y=(a[40:,11]-a[40,11])/e
 print(f,a[-1,0],x[-1],y[-1],np.max(abs(x-y)),abs(x[-1]-y[-1])/max(1e-12,abs(x[-1])))
