import sys,numpy as np
sys.path.insert(0,'../../round957/volume')
from score import center,demod,c
i=np.arange(800,961)
for q,tag in zip('lmp',['weak','mixed','pure']):
 f=f'high_{q}200_.04_960_2'
 a=np.loadtxt(f+'.txt')
 b=np.loadtxt('../../round947/reunion/'+f+'.txt')
 assert np.array_equal(a,b)
 a=a.reshape(961,2,3,10)[:,0,1]
 v=np.load(f+'.vol.npy')
 assert v.shape==(961,25,241)
 for (R,w),p in zip([(36,2),(28,2),(42,2),(36,4)],np.loadtxt(tag+'.txt')):
  z=demod(center(v,R,w)/c,a[:,6])[0]
  y=np.array([z[450],z[960],np.polyfit(i,z[i],1)[0]])
  print(q,R,w,'x450 x960 slope',y,'residual',y-p,'point criteria',abs(y[0]/1.52976810-1)<.05,abs(y[1])<.03,abs(y[2])<.00005,'finite criteria',np.all(abs(y-p)<[.005,.003,.00001]))
