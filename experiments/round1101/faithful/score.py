import numpy as np
from run import plan
for i,j,mode in plan:
 a=np.loadtxt(f'{i}_{j}_{mode}.txt')
 assert a.shape==(401,8) and np.isfinite(a).all()
 m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
 B=1 if i else m/np.sqrt(m*m+(2-2*np.cos(2*np.pi/25))/8)
 ref=(B*.009208151015845567)**2*np.exp(-1/49)
 z=a[:,6:]*np.array([i,j])/ref
 J=z[-101:] if i else z[-101:,1:]
 print(i,j,mode,'writes',z[0],'medians',np.median(J,axis=0),'correct',(J>.1).sum(0),'opposite',(J<-.1).sum(0),'joint',sum(np.min(J,axis=1)>.1),'E0,E100 frac',a[0,4],np.median(a[-101:,5])/a[0,4])
