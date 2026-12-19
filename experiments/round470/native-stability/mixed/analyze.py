from glob import glob
import numpy as np
for f in sorted(glob('*.txt')):
 a=np.loadtxt(f,skiprows=1)
 t=a[:,0]
 z=a[:,1]
 print(f,int(t[-1]),'ydiff',z.min(),z.max(),'E100 initial and min',a[0,3],min(a[:,3]),'max raw',max(a[:,5])/a[0,5],'projected',max(a[:,6])/a[0,6])
 if f=='check.txt':
  i=(t>=3000)&(t<=9000)
  print('check',np.polyfit(t[i],np.log(a[i,6]),1)[0])
