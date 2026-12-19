import numpy as np,glob
for f in sorted(glob.glob('sat*.dat')):
 d=np.loadtxt(f,skiprows=1)
 z=d[(d[:,0]>=6000)&(d[:,0]<=9000)]
 o=d[(d[:,0]>=3000)&(d[:,0]<=9000)]
 growth=np.polyfit(o[:,0],np.log(o[:,1]),1)[0]
 frac=(z[:,9]+z[:,10])/z[:,7:12].sum(1)
 low=(z[:,14]+z[:,15])/(z[:,9]+z[:,10])
 phase=np.unwrap(np.angle(z[:,21]+1j*z[:,22]))
 freq=-np.polyfit(z[:,0],phase,1)[0]
 hits=d[d[:,1]>1]
 print(f,d[-1,0],'growth',growth,'Ypeak',d[:,1].max(),'tonset',hits[0,0] if len(hits) else -1,'k2 frac',frac.mean(),'low',low.mean(),'freq',freq,'E0',d[0,4:7],'Emin',d[:,4:7].min(0),'Elast',d[-1,4:7])
