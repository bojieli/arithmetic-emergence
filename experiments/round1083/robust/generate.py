import numpy as np,sys,secrets
seed=int(sys.argv[1]) if len(sys.argv)>1 else secrets.randbits(64)
open('private/seed','w').write(str(seed)+'\n')
rng=np.random.default_rng(seed)
for n in [125,625]:
 b=np.concatenate([np.load(f'{k}{n}.npy') for k in ['bank','held']])
 labels=np.repeat(np.arange(len(b)),200)
 for i,e in enumerate([.00025,.001,.005,.015,.03,.06]):
  for j,f in enumerate([1,.5,.1,.02,0]):
   m=max(1,int(np.ceil(f*(n-1))))
   y=rng.permutation(labels)
   ix=rng.random((len(y),b.shape[1],n-1)).argsort(-1)[:,:,:m]+1
   obs=np.concatenate([b[y,:,:1],np.take_along_axis(b[y],ix,axis=2)],axis=2)
   obs+=rng.uniform(-e,e,obs.shape)
   obs=np.take_along_axis(obs,rng.random(obs.shape).argsort(-1),axis=2)
   np.savez(f'draw/{n}_{i}_{j}.npz',n=n,e=e,obs=obs)
   np.save(f'private/{n}_{i}_{j}.npy',y)
