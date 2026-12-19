import numpy as np,sys
from pathlib import Path
sys.path.insert(0,'../../round600/abelian')
from bands import make
q=np.arange(125).reshape(5,5,5).transpose(1,0,2).ravel()
M=make(1)[0][q][:,q]
y,x,z=np.indices((5,5,5)).reshape(3,-1)
U=sum(np.exp(2j*np.pi*k*((z[:,None]-z)/5+x[:,None]/25)) for k in range(-2,3)).real/5
U*=((x[:,None]==x)&(y[:,None]==y))
C=U@M@U.T
assert np.max(abs(U@U.T-np.eye(125)))<1e-13
np.save('map.npy',U)
idx=np.array([np.flatnonzero(abs(row)>1e-12) for row in C])
assert np.max(abs(np.take_along_axis(C,idx,1)-np.take_along_axis(C,idx,1)[0]))<2
print(idx.shape)
np.save('matrix.npy',C)
ids=idx[0]
s=Path('../../round592/comparison/evolve.cu').read_text()
def decl(typ,name,values):
 return '__constant__ '+typ+' '+name+'[]={'+','.join(map(str,values))+'};\n'
s=s.replace('__global__',decl('int','indices',idx.ravel())+decl('double','coeff',np.take_along_axis(C,idx,1).ravel())+'__global__')
s=s[:s.index(' double grad=')]+f''' double grad=0;
 for(int b=0;b<{len(ids)};b++)grad+=coeff[k*{len(ids)}+b]*fld(indices[k*{len(ids)}+b]);
 grad*=(1+v)*.5;
'''+s[s.index(' auto lap='):]
s=s[:s.index(' auto mean=')]+s[s.index(' old[c]=init'):]
Path('evolve.cu').write_text(s)
