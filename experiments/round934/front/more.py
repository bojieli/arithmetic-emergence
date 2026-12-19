from common import *
D=np.mean((T[idx]-T)**2,axis=2)
print(D.min(),D.max())
from cell import word
print('tour offset after shift by 25',np.argwhere(np.all(T[moves[tourpath[:,0,None],np.arange(N)]]==np.roll(tour,-25,axis=0)[:,None,:],axis=(0,2))).ravel())
