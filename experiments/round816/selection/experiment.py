import sys,numpy as np
from itertools import permutations
from scipy.sparse.linalg import cg,LinearOperator
from scipy.linalg import cholesky,solve_triangular
sys.path.insert(0,'../../round718/mixing')
import cell as c
with open('../../round741/boost/0_2.bin','rb') as f:
 L=int(np.fromfile(f,'i',1)[0]); ids=np.fromfile(f,'i',625).reshape(125,5);np.fromfile(f,'d',250); b=np.fromfile(f,'d').reshape(L,125)
N=125
M=(4*np.eye(N)-np.eye(N)[ids[:,1:]].sum(1))/8
assert np.array_equal(M,c.M) and np.array_equal(c.b[c.H],b)
P=c.indices(c.G)
base=c.word*5
def modular():
 a=np.rint(20*np.sqrt(c.b)).astype(int);p=10007
 z=np.array([400*pow(int(x*x),-1,p)%p for x in a],dtype='i8')[P]
 for i in range(N):
  j=i+np.flatnonzero(z[i:,i])[0]
  z[[i,j]]=z[[j,i]];z[i]=z[i]*pow(int(z[i,i]),-1,p)%p
  z[i+1:]=(z[i+1:]-z[i+1:,i,None]*z[i])%p
 assert np.array_equal(np.diag(z),np.ones(N))
 return p
def edits(k):
 for i in range(L):
  w=base[i:]+base[:i]
  for q in sorted(set(map(''.join,permutations(w[:k])))):
   if q[0]==w[0] or q[-1]==w[k-1]:continue
   if c.seq(q)[1]!=c.seq(w[:k])[1]:continue
   s=q+w[k:]
   yield i,w[:k],q,s
def table(word):
 path,end=c.seq(word)
 assert end==(0,0,0)
 return c.b[P[[c.I[v] for v in path]]],len(set(path))
def D(x):return np.roll(x,-1,axis=0)-x
def T(x):return np.roll(x,1,axis=0)-x
def G(x):return (4*x-sum(x[:,k] for k in ids[:,1:].T))/8
def solve(a,h):
 z=1/a
 means=z.mean(0)
 # inverse weighted periodic gradient exactly on zero means
 def pre(v):
  y=-np.cumsum(v.reshape(L,N),axis=0)
  y=(y-(z*y).mean(0)/means)*z
  r=np.roll(np.cumsum(y,0),1,0)
  return (r-r.mean(0)).ravel()
 def op(v):
  x=v.reshape(L,N)
  return (T(a*D(x))+h*h*G(x)).ravel()
 rhs=-T(a).ravel()
 lin=lambda f:LinearOperator((L*N,L*N),dtype=float,matvec=f)
 y,err=cg(lin(op),rhs,M=lin(pre),rtol=3e-12,maxiter=500)
 assert err==0
 x=y.reshape(L,N);x-=x.mean(0)
 penalty=h*h*np.mean(x*G(x))
 k=np.mean(a*(1+D(x))**2)+penalty
 bound=np.mean((op(x)-rhs)**2)/(a.min()*4*np.sin(np.pi/L)**2)
 return k,penalty,bound
if __name__=='__main__':
 print('rank 125 mod',modular())
 print('permutation primitive changes by length')
 for k in range(2,8):
  print(k,len(list(edits(k))))
 words=[(-1,'base','base',base)]
 for k in range(2,8):
  if len(words)>1:break
  words+=list(edits(k))
 print('k',k-1)
 with open('edits.tsv','w') as f:
  print('start old new offsets h K penalty residualBound speedStd det0',file=f)
  for i,w,q,s in words:
   a,n=table(s)
   u=(1/a).mean(0);b0=1/u
   for h in (0,.02,.04,.08):
    K,pen,bound=solve(a,h)
    print(i,w,q,n,h,K,pen,bound,np.std(np.sqrt(b0)),np.log(u/u.mean()).sum()/2,file=f)
    if not h:assert abs(K-b0.mean())<1e-12
 t=np.genfromtxt('edits.tsv',names=True,encoding=None,dtype=None)
 for h in (0,.02,.04,.08):
  r=t[t['h']==h];y=r['K'][1:]-r['K'][0]
  print('h,baseK,minimum change,index,win count,largest, max bound')
  print(h,r['K'][0],min(y),r[np.argmin(y)+1],sum(y<0),max(y),max(r['residualBound']))
