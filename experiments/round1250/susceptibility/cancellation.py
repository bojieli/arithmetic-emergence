from score import *
rows=[]
for path in sorted(Path('.').glob('g_*_4096.npz')):
 h=path.stem.split('_')[1]
 q=np.load(path)['y']
 t=q[:,0]; y=.02*(q[:,[3,7]]-shift(t)[:,None])
 for lag in [0,180,360,540,720]:
  z=.5*(y+np.vstack([np.zeros((2*lag,2)),y[:len(t)-2*lag]]))
  z=np.c_[z,z[:,1]-z[:,0]]
  for l,r in [(1200,3072),(1200,4096)]:
   x=z[(t>=l)&(t<=r)]
   for i,a in enumerate(x.T):
    rows.append(dict(h=h,lag=lag,l=l,r=r,mode=i,peakage=max(abs(a)),rms=np.sqrt(np.mean(a*a)),mean=a.mean(),peak32=max(abs(a[64:]-a[:-64]))*1e6/32,final=a[-1]))
save('cancel',rows)
