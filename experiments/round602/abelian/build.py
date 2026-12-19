import numpy as np,sys
from pathlib import Path
sys.path.insert(0,'../../round600/abelian')
from bands import make
M,C=make(1)
q=np.arange(125).reshape(5,5,5).transpose(1,0,2).ravel()
M=M[q][:,q];C=C[q][:,q]
y,x,z=np.indices((5,5,5)).reshape(3,-1)
U=np.zeros((125,125),complex)
for k in (0,1,2):
 for b in range(5):
  cols=(x[:,None]==np.arange(5))*np.exp(2j*np.pi*(b*y+k*z)/5)[:,None]/5
  H=cols.conj().T@M@cols
  assert np.max(abs(H.imag))<1e-12
  if k==0:piece=cols@cols.conj().T
  else:
   e,V=np.linalg.eigh(H.real)
   V*=np.sign(V[np.argmax(abs(V),axis=0),np.arange(5)])
   plane=np.exp(2j*np.pi*np.outer(np.arange(5),np.arange(5)*k)/5)/np.sqrt(5)
   piece=cols@plane@V.T@cols.conj().T
  U+=piece if k==0 else piece+piece.conj()
U=U.real
print('orthogonality, intertwining, vacuum',*[np.max(abs(a)) for a in (U.T@U-np.eye(125),C@U-U@M,U@np.ones(125)-1)])
assert max(np.max(abs(a)) for a in (U.T@U-np.eye(125),C@U-U@M))<1e-12
np.save('map.npy',U)
ids=np.flatnonzero(abs(C[0])>1e-12)
print('stencil',len(ids))
def index(i,j,k):
 return ((y+i)%5*25+(x+j)%5*5+(z+k)%5)
idx=np.stack([index(y[t],x[t],z[t]) for t in ids],axis=1)
test=np.zeros_like(C);test[np.arange(125)[:,None],idx]=C[0,ids]
assert np.max(abs(C-test))<1.e-12
s=Path('../../round592/comparison/evolve.cu').read_text()
def decl(typ,name,values):
 return '__constant__ '+typ+' '+name+'[]={'+','.join(map(str,values))+'};\n'
s=s.replace('__global__',decl('int','indices',idx.ravel())+decl('double','coeff',C[0,ids])+'__global__')
s=s[:s.index(' double grad=')]+f''' double grad=0;
 for(int b=0;b<{len(ids)};b++)grad+=coeff[b]*fld(indices[k*{len(ids)}+b]);
 grad*=(1+v)*.5;
'''+s[s.index(' auto lap='):]
s=s[:s.index(' auto mean=')]+s[s.index(' old[c]=init'):]
Path('evolve.cu').write_text(s)
s=Path('../../round592/comparison/validate.py').read_text().replace("s.index('__global__')","s.index('__constant__')").replace(".replace('__global__ void'",".replace('__constant__','const').replace('__global__ void'")
s=s[:s.index('  l,m,z=')]+'''  import sys
  sys.path.insert(0,'../../round600/abelian')
  from bands import make
  C=make(1)[1]
  q=np.arange(125).reshape(5,5,5).transpose(1,0,2).ravel()
  grad=(1+x)*(C[q][:,q]@a.reshape(125,-1)).reshape(x.shape)/2
'''+s[s.index('  expected='):]
Path('validate.py').write_text(s)
