from read import *
for q in tags:
 z=np.load(f'../../round858/memory/fold_{tags[q]}_1.0_0.0625_4320_10000_145.npz')
 a=z['A'];y=z['Y'];u=z['R']*1e-6
 f=features(a)
 d=(features(a+.001*y)-features(a-.001*y))/.002
 x=d-CubicSpline(np.arange(len(f)),f)(np.arange(len(f)),1)*u[:,None]
 for n in [16,64,128,256]:
  X=np.vstack([x.T,u]).cumsum(1)
  X=(X[:,n:]-X[:,:-n])/n
  X=X[:,540:4000-n]
  print(q,n,'age',np.round(np.corrcoef(X)[-1,:-1],3),'rate',np.round(np.corrcoef(np.diff(X))[-1,:-1],3))
