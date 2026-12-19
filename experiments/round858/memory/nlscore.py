from analyze import *
for h,dt,T in [(2.,.125,4320),(2.,.0625,4320),(1.,.125,1260),(1.,.0625,1260)]:
 if not all(Path(f'nl_{q}_{h}_{dt}_{T}.npz').exists() for q in tags):continue
 print(h,dt,T)
 z=load('fold_*_2.0_0.0625_8640_10000_145') if h==2 and dt==.0625 else load(('*' if dt==.125 else 'fold_*')+f'_{h}_{dt}_4320_10000_145')
 ref=data(z)[:,:T+1]
 X=np.array([np.load(f'nl_{q}_{h}_{dt}_{T}.npz')['ages'] for q in tags])
 print('finite time baseline error',np.max(np.abs(X[:,0])))
 for a,m,p in [(1.,1,2),(.25,3,4)]:
  plus=X[:,m]/a+.0031655*120*1e6
  minus=-X[:,p]/a+.0031655*120*1e6
  odd=(plus+minus)/2
  even=(plus-minus)/2
  print('amplitude',a,'W M P M-W P-W')
  for name,q in [('curvature',ref),('odd',odd),('even',even),('plus',plus),('minus',minus),('odd−curvature',odd-ref),('plus−curvature',plus-ref)]:
   y=np.vstack([q,q[1:]-q[0]])
   print(name,'RMS',np.round(np.mean(y[:,540:T]**2,axis=1)**.5,2))
   if name in ('curvature','odd','plus','minus'):
    print('MW rates 540 720 900 1080',np.round([slope(y[3,l:l+181],np.arange(181)) for l in [540,720,900,1080]],4))
    if T==4320:print('MW 180 windows',np.round([slope(y[3,l:l+181],np.arange(181)) for l in range(540,T-179,180)],2))
