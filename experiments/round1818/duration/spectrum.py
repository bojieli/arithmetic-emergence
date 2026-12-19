import numpy as np,re
s=open('graph.h').read()
def v(k):return np.fromstring(re.search(k+r'\[\d+\]=\{([^}]+)',s)[1],sep=',')
M=(4*np.eye(125)-sum(np.eye(125)[v(k).astype(int)] for k in ['nx','px','ny','py']))/8
assert np.array_equal(M,M.T)
eig=np.linalg.eigvalsh(M)
out=[]
for name in ['r0','i0','r1','i1']:
 x=np.tile(v(name),5)
 lam=x@M@x/(x@x)
 assert np.max(abs(M@x-lam*x))<1e-12
 out.append(lam)
 eig=np.delete(eig,abs(eig-lam).argmin())
assert abs(eig[0])<1e-12 and eig[1]>.1
out.extend(eig[1:]);assert len(out)==124
np.savetxt('spectrum.txt',out)
