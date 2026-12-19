from calibrate import *
for key in ['free','null']:
 for q in 'lp':
  k='lmp'.index(q)
  beta=np.vstack([np.zeros(54),np.load('../../round1027/rate/coef.npy')[k],np.load('../../round1031/tangent/calsmooth.npy')[k,1],np.load('calsmooth.npy')[k,1]])
  for sign in [1,-1]:
   z=np.load(f'{q}_{key}_{sign}.npz')
   y,H,t=record(rest(q),z['x'][:,z['cl']],z['b'],np.arange(len(z['b'])))
   err=1e6*(t[:,None]-H[:,:54]@beta.T)
   print(key,q,sign,np.sqrt((err**2).mean(0)).round(3),err[2096:2177].mean(0).round(3))
