import glob,numpy as np
for p in sorted(glob.glob('seed.*.txt')):
 d=np.loadtxt(p);t=d[:,0]
 print(p,t[d[:,4]<.99*d[0,4]][:1],d[:,4].min())
