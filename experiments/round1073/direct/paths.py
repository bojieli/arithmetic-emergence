import sys
sys.path.insert(0,'../../round1072/tracker')
from jitter import *
D={}
for n in [945,947,970]:
 for q in 'lmp':
  t,y,h,x,v,A,rawx,use,ramp,f=get(n,q)
  ph=np.loadtxt(f+'.txt').reshape(-1,2,3,10)[:,0,1,6]
  path=np.zeros_like(x)
  for i in range(32,len(t)):
   I=slice(i-32,i+1)
   u=np.arange(-32,1)/32
   p=2*(ph[I]-ph[i])
   B=np.vander(u,3,increasing=True)
   C=np.column_stack([B,B*np.cos(p)[:,None],B*np.sin(p)[:,None]])
   path[i]=np.linalg.lstsq(C,rawx[I],rcond=None)[0][0]
  D[q+str(t[-1])]=np.array([x,path,rawx])*c
  print(n,q,'max causal vs centered',max(abs(path-x)),'peak raw',max(abs(rawx-x)))
np.savez('paths.npz',**D)
