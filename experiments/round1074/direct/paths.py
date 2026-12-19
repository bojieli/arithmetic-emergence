import sys
sys.path.insert(0,'../../round1058/action')
from test import *
D={}
for tag in ['rest','plus','minus']:
 rec=np.loadtxt('../../round990/offset/'+tag+'_p200_.04_720_2.txt').reshape(-1,2,3,10)[:,0,1]
 rawx=rec[:,3]/c;ph=rec[:,6];x=trend(rawx,ph)
 path=np.zeros_like(x)
 for i in range(32,len(x)):
  I=slice(i-32,i+1)
  u=np.arange(-32,1)/32
  p=2*(ph[I]-ph[i])
  B=np.vander(u,3,increasing=True)
  C=np.column_stack([B,B*np.cos(p)[:,None],B*np.sin(p)[:,None]])
  path[i]=np.linalg.lstsq(C,rawx[I],rcond=None)[0][0]
 D[tag]=np.array([x,path,rawx])*c
np.savez('paths.npz',**D)
