import glob,numpy as np
for f in sorted(glob.glob('r0*.txt')):
 a=np.loadtxt(f,skiprows=1)
 assert len(a)==100001
 x=a[:-1].reshape(1000,100,10)
 np.savez_compressed(f[:-4]+'.npz',start=a[0],end=a[-1],mean=x.mean(1),lo=x.min(1),hi=x.max(1))
