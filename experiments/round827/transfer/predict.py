from init import data
import sys,numpy as np
sys.path.insert(0,'../../round786/speeds')
from modes import operator,U,V,mu,W,ids
sys.path.insert(0,'../../round718/mixing')
import cell
paths=np.load('paths.npz')['paths']
assert paths.shape==(9,2,125)
nbr=np.array([[cell.I[cell.mul(s,g)] for s in cell.steps.values()] for g in cell.G])
for i in range(3,9):
 for j in range(2):
  path=paths[i,j]
  assert np.all((nbr[path]==np.roll(path,-1)[:,None]).any(1))
  tag=f'seed{i}{j}'
  idx,d=data(tag)
  assert np.array_equal(ids,idx) and np.array_equal(d,cell.b[cell.indices(cell.G)[path]])
  K=operator(d,.04,mu,V)
  speed=np.sqrt(operator(d,.04,0,U[:,:1])[0,0])
  w,p=np.linalg.eigh(K)
  H=V.T@W[0]@V
  weight=np.diag(p.T@H@p)/np.trace(H)
  print(tag,speed,np.sqrt(weight@w),np.sqrt(1/(weight@(1/w))),np.sqrt(weight@(np.sqrt(w)-speed)**2),len(set(path)))
