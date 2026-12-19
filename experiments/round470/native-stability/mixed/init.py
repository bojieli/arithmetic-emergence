import sys,numpy as np
for f in sys.argv[1:]:
 d=np.load(f)
 q=np.stack([d['X']-1,d['P']])
 if q.ndim==4:q=np.repeat(q[:,:,:,None,:],5,axis=3)
 assert q.shape==(2,4002,5,5,5)
 q.astype('d').tofile(f[:-4]+'.bin')
