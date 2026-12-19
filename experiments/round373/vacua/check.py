import numpy as np
n=5
x,y,w,z=np.indices((n,)*4).reshape(4,-1)
I=np.eye(n**4)
def U(a,b,c,d):return I[np.ravel_multi_index((a%n,b%n,c%n,d%n),(n,)*4)]
M=sum(2*I-u-u.T for u in [U(x+1,y,w,z),U(x,y+1,w,z+x),U(x,y,w+1,z)])/8
e=np.linalg.eigvalsh(M)
print('cell eigenvalues',e[:10],e[-1])
rng=np.random.default_rng(373)
sign=rng.choice([-1,1],n**4)
for a in [1,.1,.01,0]:
 D=a*sign;H=D[:,None]*M*D[None,:]
 v=np.linalg.eigvalsh(H)
 print('scale, nullity, spectrum residual',a,(np.abs(v)<1e-12).sum(),np.max(abs(v-e*a*a)))
 assert (abs(v)<1e-12).sum()==(625 if a==0 else 1)
assert np.allclose(np.linalg.eigvalsh(M),e)
def E(q,p,c=0):
 f=q*(1+q*(.5+c*q));m=np.zeros_like(q);g=np.zeros_like(q)
 for axis in range(3):
  for j,b in zip([1,4,6,9,11,14,16],[73920,13860,-9240,-2464,2016,264,-231]):
   for h in [-j,j]:
    a=np.roll(f,-h,axis)
    if axis==1:a=np.take_along_axis(a,(Z+h*X)%5,axis=3)
    m+=b*(f-a)/(8*78125)
  T=lambda u:2*u-np.roll(u,5,axis)-np.roll(u,-5,axis)
  g+=T(q)/25+T(T(q))/300
 return .5*np.sum(f*m+q*g+p*p),-(1+q+3*c*q*q)*m-g
X,Y,W,Z=np.indices((10,15,20,5))
s=sign.reshape((5,)*4)[X%5,Y%5,W%5,Z]
q,p=rng.normal(size=(2,)+s.shape)
for c in [0,1/6]:
 a,h=E(q,p,c);b,j=E(s*(q+1)-1,s*p,c)
 err=abs(b/a-1),np.max(abs(j-s*h))
 print('c, energy and force residuals',c,*err)
 assert (max(err)<1e-10)==(c==0)
for a in [1e-3,1e-4,1e-5]:
 print('amplitude, cubic relative force change',a,np.linalg.norm(E(q*a,p*a,1/6)[1]-E(q*a,p*a)[1])/np.linalg.norm(E(q*a,p*a)[1]))
