import numpy as np
for q in 'lmp':
    d=np.einsum('ijk,jk->i',np.load(f'obs_{q}.npy'),np.load(f'variation_{q}.npy')[:2177])*3165.5
    np.save('direct_'+q+'.npy',d)
