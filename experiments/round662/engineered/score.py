import numpy as np,glob
for f in sorted(glob.glob('*_.0*.txt')+glob.glob('../../round657/leak/*_.0*.txt')):
 d=np.loadtxt(f,ndmin=2)
 if len(d)<25:continue
 assert np.all(np.diff(d[:,0])==5000) and np.isfinite(d).all()
 e=d[:,6]; ref=np.median(e[1:5])
 z=np.convolve(e,np.ones(20)/20,'valid')
 print(f,int(d[-1,0]),e[-1]/ref,'first 1%,10%',*[next(iter(d[5:,0][e[5:]<v*ref]),None) for v in (.99,.9)],'100k smoothed',*[next(iter(d[19:,0][z<v*ref]),None) for v in (.99,.9)])
