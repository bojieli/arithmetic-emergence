import glob,numpy as np
for f in sorted(glob.glob('weak_*.txt')):
 d=np.loadtxt(f,skiprows=1)
 print(f,d[0,3],d[0,4])
 for t in range(5000,int(d[-1,0])+1,5000):
  z=d[(d[:,0]>t-5000)&(d[:,0]<=t)]
  print(t,'rate %.8g E100 %.6f E200 %.6f factor %.5f'%(np.polyfit(z[:,0],np.log(z[:,6]),1)[0],z[:,3].mean(),z[:,4].mean(),z[-1,6]/d[0,6]))
