import numpy as np,glob
for f in sorted(glob.glob('native*.npz')):
 d=np.load(f)
 np.stack([d['X']-1,d['P']]).astype('d').tofile(f[:-4]+'.bin')
