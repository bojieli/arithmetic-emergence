import numpy as np
from pathlib import Path
n=25
j=np.arange(n)
x,z=divmod(j,5)
nx=((x+1)%5)*5+z
ny=x*5+(z+x)%5
px,py=map(np.argsort,(nx,ny))
def edges(p,q):
 return np.vstack((np.eye(len(p))[p]-np.eye(len(p)),np.eye(len(p))[q]-np.eye(len(p))))/np.sqrt(8)
D=edges(nx,ny)
M=D.T@D
a,b=np.divmod(np.arange(125),25)
y,c=np.divmod(b,5)
Dx=((a+1)%5)*25+b
Dy=a*25+((y+1)%5)*5+(c+a)%5
D5=edges(Dx,Dy)
L=np.eye(25)[5*a+c]
def check(u,v):
 assert np.max(abs(u-v))<2e-14
check(D5.T@D5@L,L@M)
assert np.all(ny[nx]%5==(nx[ny]+1)%5)
u,g=np.random.default_rng(721).normal(size=(2,25))
for t in [u*(2+u),g*g]:
 A=D5@(L@t)
 B=D@t
 check(A,np.r_[L@B[:n],L@B[n:]])
 check(D5.T@A,L@(D.T@B))
 check(A@A/125,B@B/25)
def eig(k):
 S=np.roll(np.eye(5),1,axis=1)
 return np.linalg.eigh((np.diag(4-2*np.cos(2*np.pi*k*np.arange(5)/5))-S-S.T)/8)
e,V=eig(1)
assert e[0]<eig(2)[0][0]
v=V[:,0]*np.sign(V[0,0])*np.sqrt(5)
assert v.min()>0
phi=np.exp(2j*np.pi*x/5)
psi=v[x]*np.exp(2j*np.pi*z/5)
m=np.sqrt((1-np.cos(2*np.pi/5))/4)
mc=np.sqrt(e[0])
for p,r in ((phi,m),(psi,mc),(phi**2,np.sqrt((1-np.cos(4*np.pi/5))/4))):check(M@p,p*r*r)
Z=np.array([phi,psi,phi.conj(),psi.conj(),np.ones(25)])
check(Z@Z.T.conj()/25,np.eye(5))
print('q1,q2 squared rates',e,eig(2)[0],'u',v,'rates',m,mc)
with open('graph.h','w') as f:
 for k in ['nx','ny','px','py']:
  print('constexpr int',k+'[25]={'+','.join(map(str,globals()[k]))+'};',file=f)
 for k,q in enumerate((phi,psi,phi**2)):
  for t,h in zip('ri',(q.real,q.imag)):
   print(f'constexpr double {t}{k}[25]={{'+','.join(map(str,h))+'};',file=f)
 print(f'constexpr double m0={m},m1={mc},m2={np.sqrt((1-np.cos(4*np.pi/5))/4)};',file=f)
