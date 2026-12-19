import numpy as np
from pathlib import Path
for case,p,t in [('boost10','boost10_.05.txt',17706302),('boost','boost_.05.txt',27168486),('seed620','../../round657/leak/weak_1e-05_.05.txt',40407428),('zero','../../round657/leak/weak_0_.05.txt',51059862)]:
 a=np.loadtxt(p)
 assert np.all(np.diff(a[:,0])==5000) and np.isfinite(a).all()
 e=a[:,6];r=np.median(e[1:5]);z=np.convolve(e,np.ones(20)/20,'valid')
 times=[a[5:,0][e[5:]<.99*r][0],a[19:,0][z<.99*r][0],a[19:,0][z<.99*np.median(e[6:25])][0]]
 print(case,t,'crossings',*times,'percent',100*(np.array(times)/t-1))
