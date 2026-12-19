import numpy as np,sys
sys.path.insert(0,'../../round600/abelian')
from bands import make,graph
M=make(1)[0]
idx=np.column_stack([np.arange(125),graph(1)[1][:4].T])
w=np.array([.5]+[-.125]*4)
assert np.max(abs(np.take_along_axis(M,idx,1)-w))==0
for fam in ('mixed','pure','weak'):
 d=np.load('../../round494/moving/'+fam+'.npz')
 x,y=np.indices((5,5));opp=(-x%5*5+-y%5).ravel();v=np.arange(25)
 l=np.searchsorted(v[v<=opp],np.minimum(v,opp))
 a=d['A'][::25]
 X=np.zeros((2,801,25,5));X[0]+=a[:,0,l,None]
 for j in range(1,5):
  z=2*(a[:,2*j-1,l,None]+1j*a[:,2*j,l,None])*np.exp(4j*np.pi*j*np.arange(5)/5)
  X[0]+=z.real;X[1]+=j*d['w']*z.imag
 a=X.transpose(0,2,3,1).reshape(2,125,-1)
 r=np.arange(801)*.5
 for eps in (0,1e-5,1e-7):
  b=a+eps*np.random.default_rng(620).normal(size=(2,125,1))*np.array([1,.4])[:,None,None]*np.exp(-r*r/288)
  with open(f'{fam}_{eps}.bin','wb') as f:
   b=np.concatenate((b,np.repeat(b[:,:,-1:],800,axis=2)*400/(np.arange(801,1601)*.5)),axis=2)
   rfull=np.arange(1601)*.5
   idx.astype('i').tofile(f);w.tofile(f);(b*rfull).tofile(f)
