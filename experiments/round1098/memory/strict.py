import numpy as np
from itertools import combinations,product
from pathlib import Path
with open('abelian.bin','rb') as f:
 C=np.fromfile(f,'d',15625).reshape(125,125)
 A,m=np.fromfile(f,'d',2)
 F=np.fromfile(f,'d',750).reshape(6,125)
V=np.array(list(product(range(5),repeat=3)))
U=np.exp(2j*np.pi*(V@V.T)/5)/np.sqrt(125)
p=np.arange(125)
rng=np.random.default_rng(10983)
for j in range(5):
 ids=25*np.arange(5)+5*j+1
 targets=rng.permutation(ids)
 p[ids]=targets
 p[(-V[ids]%5)@[25,5,1]]=(-V[targets]%5)@[25,5,1]
assert np.array_equal(np.sort(p),np.arange(125))
Q=U[:,p]@U.conj().T
assert max(abs(Q.imag).ravel())<1.e-12
Q=Q.real
K=Q@C@Q.T
X=F@Q.T
assert abs(X[:4]-F[:4]).max()<1e-12
assert abs(Q@Q.T-np.eye(125)).max()<1e-12
assert abs(np.linalg.eigvalsh(K)-np.linalg.eigvalsh(C)).max()<1e-12
assert np.max(abs(K-K[0,((V[None,:,:]-V[:,None,:])%5)@[25,5,1]]))<1e-12
ix=[]
for i in range(1,125):
 j=(-V[i]%5)@[25,5,1]
 if i>j:continue
 sep=min(abs(np.delete(K[0],[i,j])-K[0,i]))
 if sep>1e-5:ix.append(i)
triples=[v for v in combinations(ix,3) if round(np.linalg.det(V[list(v)]))%5]
a=list(triples[0])
print('permutation',p)
for i in a:
 j=(-V[i]%5)@[25,5,1]
 print(V[i],K[0,i],min(abs(np.delete(K[0],[i,j])-K[0,i])))
print('det',np.linalg.det(V[a]))
for j in range(4):
 with open(f'strict{j}.bin','wb') as f:
  for v in [K,np.array([A,m]),X]:v.tofile(f)
 Path(f'strictplan{j}').write_text(Path('plan').read_text().splitlines()[-4+j]+'\n')
