from probe import *
from geometry import m0
R=25*((-y)%5)+5*((-x)%5)+z
Z=25*y+5*x+(z+1)%5
assert np.array_equal(M[R][:,R],M) and np.array_equal(M[Z][:,Z],M)
a=X.real+1j*Y.real
_,s,v=np.linalg.svd(P.T@(a[:,None]*O)/np.sqrt(125),full_matrices=False)
q=O@v[-1].conj()
q*=np.exp(-1j*np.angle(q[np.argmax(abs(q))]))
assert max(abs(a[R]-a).max(),abs(q[R]+q).max(),abs(q[Z]-np.exp(2j*np.pi/5)*q).max())<1e-12
assert max(abs(M@a-m0**2*a).max(),abs(M@q-m1**2*q).max())<1e-12
pairs=np.loadtxt('../../round1316/interference/carriers.txt').reshape(8,4,125)
for case,b,c in [(1,a,C[:,0]),(2,X,q),(4,a,q),(5,a,O@v[0].conj())]:
 pairs[case]=np.stack([b.real,b.imag,c.real,c.imag])
for i in [0,1,2,3,4,5]:
 t=pairs[i]
 assert abs(t@t.T/125-.5*np.eye(4)).max()<1e-12
 b,c=t[::2]+1j*t[1::2]
 print('case',i,'sum',np.linalg.norm(P.T@(b*c))/np.sqrt(125),'degree5',abs(poly(c)))
np.savetxt('carriers.txt',pairs.reshape(32,125),fmt='%.17g')
