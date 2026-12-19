from analysis import *
for p in sorted(Path('.').glob('surf*.npz')):
 print(p)
 x=np.load(p)['q']
 y=x.copy()
 y[:,:,:6]=np.cumsum(x[:,:,:6],axis=1)
 print('total',y[:,-1,0].round(3))
 for i in [2,3,4,5,6,7,8,9]:
  q=y[:,i]
  err=q[:,3]-q[:,0]-q[:,4:8].sum(1)
  print(cuts[i],q[0,[3,0,4,5,6,7]].round(3),err.round(3))
