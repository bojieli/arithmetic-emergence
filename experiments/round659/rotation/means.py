import numpy as np,glob
for f in sorted(glob.glob('*_.05.txt')):
 d=np.loadtxt(f);assert len(d)==20001
 a=4*np.pi*d[:,6];r=a[60:81].mean();z=a[-200:].mean()
 print(f,r,z,z/r,z/14)
