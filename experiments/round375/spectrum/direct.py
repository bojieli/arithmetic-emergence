import numpy as np
from itertools import permutations,product
# Independent determinant via permutation expansion over F_11, with primitive fifth root 3.
n=5;p=11;X=np.arange(n);F=np.array([(0,)+z for z in product(range(5),repeat=4)])
K=(F[:,None,:]+X[None,:,None])%5
B=np.array([(pow(3,j,p)+pow(3,-j,p))%p for j in X.tolist()])[K]
A=np.roll(np.eye(n,dtype=int),1,axis=1)
M=(A+A.T)[None,None,:,:]+B[...,None]*np.eye(n,dtype=int)
def det(a):
 v=0
 for perm in permutations(range(n)):
  mask=sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n))
  v+=(-1)**mask*np.prod(a[...,X,perm],axis=-1)
 return v%p
V=np.vander(np.arange(6),6,increasing=True)
def inverse(A):
 B=np.c_[A,np.eye(len(A),dtype=int)]%p
 for j in range(len(A)):
  i=j+np.flatnonzero(B[j:,j])[0];B[[j,i]]=B[[i,j]]
  B[j]=(B[j]*pow(int(B[j,j]),-1,p))%p
  for i in range(len(B)):
   if i!=j:B[i]=(B[i]-B[j]*B[i,j])%p
 return B[:,len(A):]
def gcd(a,b):
 while b:
  while len(a)>=len(b):
   z=a[-1]*pow(b[-1],-1,p)
   for j in range(1,len(b)+1):a[-j]=(a[-j]-z*b[-j])%p
   while a and a[-1]==0:a.pop()
  a,b=b,a
 return a
C=(np.stack([det(j*np.eye(5,dtype=int)-M) for j in range(6)],axis=2)@inverse(V).T)%p
assert np.all(C[:,:,5]==1)
for f,c in zip(F,C):
 g=c[0].tolist()
 for b in c[1:]:g=gcd(g,b.tolist())
 yes=bool(f[1] and np.all(f==X*f[1]%5))
 if bool(len(g)>1)!=yes:print('extra modular candidate',f)
print('determinants',len(C)*5)
