from models import library,np
for n in [125,625]:
 b,e=library(n)
 for k,v in zip(['bank','held'],[b,e]):
  np.save(f'{k}{n}.npy',np.asarray(list(v.values())))
  open(f'{k}{n}.txt','w').write(' '.join(v)+'\n')
