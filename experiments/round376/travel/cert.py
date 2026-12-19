import numpy as np,itertools
from math import gcd
x=np.arange(5);f=np.array([(0,)+v for v in itertools.product(range(5),repeat=4)])
aff=(np.diff(f,n=2,axis=1)%5==0).all(axis=1)&(f[:,1]!=0)
U=np.roll(np.eye(5,dtype=np.int64),1,axis=1)
J=[1,-4,6,-9,11,-14,16];W=[73920,13860,-9240,-2464,2016,264,-231]
def pgcd(a,b):
 while b:
  while len(a)>=len(b):
   k=a[-1]*pow(b[-1],-1,P)%P
   for j in range(1,len(b)+1):a[-j]=(a[-j]-k*b[-j])%P
   while a and a[-1]==0:a.pop()
  a,b=b,a
 return a
def char(A):
 # trace recursion for det(lambda I - A) in characteristic > 5
 R=np.broadcast_to(np.eye(5,dtype=np.int64),A.shape)
 c=[np.ones(A.shape[:-2],dtype=np.int64)]
 for k in range(1,6):
  R=(A@R)%P
  ck=(-np.trace(R,axis1=-2,axis2=-1)*pow(k,-1,P))%P
  c.append(ck)
  R=(R+ck[...,None,None]*np.eye(5,dtype=np.int64))%P
 assert not R.any()
 return np.stack(c[::-1],axis=-1).tolist()
for kind in [0,1]:
 keep=np.ones(len(f),bool)
 for P in [31,41,61,71,101,131,151,181]:
  z=next(i for i in range(2,P) if pow(i,10,P)==1 and pow(i,5,P)!=1 and pow(i,2,P)!=1)
  def B(l):
   if kind==0:return pow(z,l,P)
   return sum(w*pow(z,l*j,P) for j,w in zip(J,W))*pow(78125,-1,P)%P
  off=sum(B(l)*np.linalg.matrix_power(U,l%5) for l in [-2,-1,1,2])
  vals=np.array([(pow(z,2*k,P)+pow(z,-2*k,P))%P for k in range(5)])
  A=(off+2*vals[(f[:,None,:]+x[None,:,None])%5][...,None]*np.eye(5,dtype=np.int64))%P
  for i,row in enumerate(char(A)):
   a=row[0]
   for b in row[1:]:a=pgcd(a,b)
   keep[i]&=len(a)>1
   if aff[i]:assert len(a)==6
  print(kind,P,z,keep.sum(),aff.sum(),np.sum(keep&~aff))
  if np.array_equal(keep,aff):break
print('moments',[sum(w*j**l for w,j in zip(W,J)) for l in range(9)])
