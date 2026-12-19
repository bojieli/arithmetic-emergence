import numpy as np,glob
for f in sorted(glob.glob('torque_*.txt')):
 a=np.loadtxt(f,skiprows=1)
 err=a[:,8]-a[0,8]+a[:,9]-a[:,10]
 print(f,a[0,8],max(abs(err/a[0,8])),max(abs(a[:,10]/a[0,8])))
 assert max(abs(err/a[0,8]))<1e-9
