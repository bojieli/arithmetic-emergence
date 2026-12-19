from itertools import product
from collections import Counter,defaultdict
import numpy as np
from math import cos,sin,pi,sqrt

def mul(a,b):
 x,y,z,w=a; X,Y,Z,W=b
 return x+X,y+Y,(z+Z+x*Y)%5,w+W
def inv(a):
 x,y,z,w=a
 return -x,-y,(x*y-z)%5,-w
def res(a):return tuple(i%5 for i in a)
V=list(product(range(5),repeat=4))
index={p:i for i,p in enumerate(V)}
S=[(1,0,0,0),(0,1,0,0),(0,0,0,1)]
S+=list(map(inv,S))
G=np.array([index[res(g)] for g in S])
M=np.array([[index[res(mul(a,b))] for b in V] for a in V])
I=np.array([index[res(inv(a))] for a in V])
# close under multiplication of generators, extending by one representative per coset
def generate(gens):
 t=np.array([0])
 while True:
  r=np.unique(M[t[:,None],gens])
  if len(r)==len(t):return tuple(r)
  t=r
todo=[((0,),[0])]
seen={(0,)}
counts=Counter()
while todo:
 h,gens=todo.pop()
 H=np.array(h)
 labels=M[:,H].min(1)
 normal=(labels[M[M[G[:,None],H],I[G,None]]]==0).all()
 n=np.sort(labels[M[H[:,None],G]],axis=1)
 equitable=(n==n[0]).all()
 assert normal==equitable
 counts[len(H),bool(normal),5 not in H]+=1
 for k in np.unique(labels)[1:]:
  u=generate(gens+[k])
  if u not in seen:
   seen.add(u);todo.append((u,gens+[k]))
print('order normal live multiplicity',len(seen))
for k,n in sorted(counts.items()):print(*k,n)
assert len(seen)==370
# enumerate all words of length r and r−1, shorter words pad with canceling pairs
def endpoints(r):
 out=set()
 for t in (r-1,r):
  for s in product(S,repeat=t):
   p=V[0]
   for g in s:p=mul(p,g)
   out.add(p)
 return out
for r in (4,5,6):
 p=endpoints(r)
 blocks=defaultdict(list)
 for g in sorted(p):
  if g>inv(g):continue
  a,b=res(g),res(inv(g))
  if a>b:g=inv(g);a=b
  x,y,z,w=g
  blocks[a].append((1,x,y,w,x*x,y*y,w*w,x*y,x*w,y*w))
 rank=np.linalg.matrix_rank
 counts=np.zeros((2,4),int)
 for k,block in blocks.items():
  a=np.array(block)
  if not any(k):a[:,1:4]=0
  r0,r1,r2=[rank(a[:,:i]) for i in (1,4,10)]
  counts[int(any(k))]+=[len(a),len(a)-r0,len(a)-r1,r2-r1]
 print('radius',r,len(p),'block counts, nullity through orders 0,1 and remaining quadratic rank (id,other)',counts.tolist())
 if r==5:assert counts[:,2].tolist()==[3,0]
# finite-h splitting in two PSD symbol examples
a=2-2*cos(2*pi/5)
d=lambda u:4*sin(u/2)**2
F=lambda u:d(u)*(d(u)-a)**2
print('w angle /2pi, height, limiting quadratic, finite h=.04,.01,.0025 symmetric curvature')
for j in (0,1,2):
 u=2*pi*j/5
 print(j/5,F(u),[a*a,4*a*sin(u)**2,None][j],[(F(u+h)+F(u-h)-2*F(u))/(2*h*h) for h in (.04,.01,.0025)])
u=np.arange(5)*2*pi/5
X=np.cos(u)*sqrt(2)
D=2*np.eye(5)-np.roll(np.eye(5),1,0)-np.roll(np.eye(5),-1,0)
B=(D@(X*X)+2*X*(D@X))/8
print('outgoing Hessian rms for normalized cos',np.std(B))
M0=sum(np.eye(625)-np.eye(625)[M[:,s]] for s in G)/8
E=np.linalg.eigvalsh(M0)
print('radius six limiting speed',1,sqrt(1+E[-1]))
# evaluate actual residual phases for X,Y,W as h→0
for h in (.04,.01,.0025):
 phase=[h,0,0,-h,0,0]
 A=sum(np.eye(625)-np.exp(1j*t)*np.eye(625)[M[:,s]] for s,t in zip(G,phase))/8
 q=d(5*h)/(25*h*h)*(np.eye(625)+A)
 print(h,np.sqrt(np.linalg.eigvalsh(q)[[0,-1]]))
print('family with intermediate scaling, paired X charges, k=1')
for h in (.04,.01,.0025):
 print(h,[abs(np.expm1(5j*h)/(5*h)+np.expm1(1j*(h+j*2*pi/5)))**2 for j in (-1,1)])
print('limit',[abs(1j+np.expm1(1j*j*2*pi/5))**2 for j in (-1,1)])
