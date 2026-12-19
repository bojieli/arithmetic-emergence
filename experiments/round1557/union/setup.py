from pathlib import Path
import numpy as np,base64,json,hashlib
exec(Path('analyze.py').read_text().split('def run(')[0].replace('solve(trace[:2401],h,lam)','solve(trace[:9601],h,lam)'))
src=Path('fit.py').read_text()
assert src.count('2401')==3
exec(src.replace('def continuous(', 'def extended(').replace('2401','9601'))
solver=Path('estimator.py').read_text()
assert solver.count(' adj=cy-B*cz')==1
src2=(solver.replace('def solve(', 'def variant(').replace(' adj=cy-B*cz',''' adj=cy-B*cz
 if method=='average':adj=(adj+adj.T)*.5
 if method in ('joint','sparse'):
  C=U.T@U
  D=U.T@(Y-Z*B)
  eig,V=np.linalg.eigh(C)
  den=eig[:,None]+eig[None,:]
  rhs=D+D.T
  H=V.T@rhs@V
  adj=V@np.divide(H,den,out=np.zeros_like(H),where=den>eig[-1]*9e-12)@V.T
  assert np.linalg.norm(C@adj+adj@C-rhs)<1e-7*np.linalg.norm(rhs)
  assert np.max(abs(adj-adj.T))<1e-5
  adj=(adj+adj.T)*.5
 if method=='sparse':
  np.fill_diagonal(adj,-np.inf)
  order=np.argsort(adj,axis=0)[::-1]
  global ranking
  ranking=order.copy()
  adj=np.zeros_like(adj)
  for j in range(125):
   idx=order[:8,j]
   design=np.column_stack((U[:,idx],Z[:,j]))
   theta,_,rank,_=np.linalg.lstsq(design,Y[:,j],rcond=3e-6)
   assert rank==9
   adj[idx,j]=theta[:-1]
   B[j]=theta[-1]
  adj=.5*(adj+adj.T)'''))
method='sparse'

exec(src2)
solve=variant
staged=src2.replace('def variant(', 'def prune(')
block=staged[staged.index('  adj=np.zeros_like(adj)'):staged.index(' np.fill_diagonal(adj,-np.inf)\n order=np.argsort')]
block=block.replace('order[:8,j]','order[:count,j]').replace('rank==9','rank==count+1')
loop='''  global stages
  stages=[]
  for count in (32,16,8):
   stages.append(order[:count].copy())
'''+''.join(' '+line for line in block.splitlines(True))+'''   np.fill_diagonal(adj,-np.inf)
   order=np.argsort(adj,axis=0)[::-1]
'''
staged=staged[:staged.index('  adj=np.zeros_like(adj)')]+loop+staged[staged.index(' np.fill_diagonal(adj,-np.inf)\n order=np.argsort'):]
staged=staged.replace('global stages','global stages,unions').replace('stages=[]','stages=[];unions=[]').replace('   adj=np.zeros_like(adj)', '''   candidates=np.zeros_like(adj,dtype=bool)
   np.put_along_axis(candidates,order[:count],True,axis=0)
   candidates=candidates|candidates.T
   unions.append(candidates)
   adj=np.zeros_like(adj)''').replace('idx=order[:count,j]','idx=np.flatnonzero(candidates[:,j])').replace('rank==count+1','rank==len(idx)+1')
exec(staged)
