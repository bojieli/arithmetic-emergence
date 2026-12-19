from geometry import *
r=np.arange(5)
F=phase(np.outer(r,r))/np.sqrt(5)
H=np.diag(4-2*np.cos(2*np.pi*r/5))-np.roll(np.eye(5),1,axis=1)-np.roll(np.eye(5),-1,axis=1)
w=np.array([np.sqrt(5)-1,-1,-1,-1,-1])
assert np.max(abs(F@v-v))<1e-13 and np.max(abs(F@w+w))<1e-13
assert np.max(abs(H@w-8*m2*m2*w))<1e-13
assert np.linalg.matrix_rank(H-8*m2*m2*np.eye(5),tol=1e-10)==4
c=C@phase(r*(r+1)//2)/np.sqrt(5)
pairs=[(X,C[:,0]),(X,c),(a,C[:,0])]+[((X+phase(i)*Y)/np.sqrt(2),c) for i in range(5)]
data=[];norms=[]
for k,(u,vv) in enumerate(pairs):
 if k==0:
  u=np.tile(vec('r0')+1j*vec('i0'),5)
  vv=np.tile(vec('r1')+1j*vec('i1'),5)
 assert np.max(abs(M@u-m0*m0*u))<1e-13 and np.max(abs(M@vv-m1*m1*vv))<1e-13
 Z=np.stack((u.real,u.imag,vv.real,vv.imag))
 assert np.max(abs(Z@Z.T/125-np.eye(4)/2))<1e-13
 data.append(Z)
 product=u*vv
 norm=np.linalg.norm(P.T@product)/np.sqrt(125)
 force=(m0*m0+m1*m1)*product+M@product
 norms.append(norm)
 print(k,'product, force, difference, second harmonic',*[float(x) for x in (norm,np.linalg.norm(P.T@force)/np.sqrt(125),np.linalg.norm(P.T@(u*vv.conj()))/np.sqrt(125),np.linalg.norm(P.T@(u*u))/np.sqrt(125))])
assert np.max(abs(np.array(norms[3:])-norms[0]*abs(1-phase(r))/np.sqrt(2)))<1e-13
np.savetxt('carriers.txt',np.array(data).reshape(-1,125),fmt='%.17g')
