import numpy as np
from itertools import product
V=np.array(list(product(range(5),repeat=4)))
N=len(V)
I=np.eye(N)
def shift(a,b,c,d):
 return I[((V+[a,b,c,d]+V[:,0,None]*[0,0,b,0])%5)@[125,25,5,1]]
x,y,w=shift(1,0,0,0),shift(0,1,0,0),shift(0,0,0,1)
M=(6*I-x-x.T-y-y.T-w-w.T)/8
s=np.ones(N);s[0]=-1
Ms=s[:,None]*M*s
E,U=np.linalg.eigh(M)
ev,idx,n=np.unique(E.round(10),return_index=True,return_counts=True)
u=np.add.reduceat(E,idx)/n
print('levels, smallest gap',len(u),min(np.diff(u)))
def design_swap(i):
 perm=np.arange(len(n));perm[i:i+2]=[i+1,i]
 m,p=u[perm],n[perm]/N
 z=u.copy()
 g=p*(m-.75)
 assert max(np.cumsum(g)[:-1])<0
 W=p[:,None]*p*(m[:,None]-m)**2
 for it in range(100):
  gaps=z[:,None]-z+np.eye(len(z))
  grad=g-(W/gaps).sum(1)
  if abs(grad).max()<2.e-14:break
  A=W/gaps**2
  d=np.r_[0,np.linalg.solve((np.diag(A.sum(1))-A)[1:,1:],grad[1:])]
  alpha=1
  while min(np.diff(z-alpha*d))<=0:alpha*=.5
  z-=alpha*d
 print('swap index, iterations, max residual',i,it,abs(grad).max())
 print('j, assigned M, multiplicity, increasing C, B before shift')
 for j in range(len(z)):print(j,round(m[j],9),n[perm[j]],round(z[j],12),round(z[j]-m[j],12))
 return (U*np.repeat((z-m)[perm]+1,n))@U.T
Bswap=design_swap(1)
B570=.75*I+.125*(w+w.T)
Bflat=I+.2*(w+w.T-w@w-w.T@w.T)
Btrace=I+.25*(w@w+w.T@w.T)
def stats(name,B):
 b=B.sum(1).mean()
 r=(B-b*I)@s
 slope=s@B@s/N
 h=U[:,1:].T@(s*(B@s))
 curvature=np.sum(h*h/E[1:])/N
 print(name,'b, speed min max, slope, curvature, normalized residual',b,*np.sqrt(np.linalg.eigvalsh(B)[[0,-1]]),slope,curvature,np.linalg.norm(r)/np.sqrt(N))
 print('t, acoustic shift, normalized shift after slope removal, spectral max discrepancy, first 5 trace diffs')
 for t in (.0001,.01,.5,1.,1.5):
  H=np.linalg.eigvalsh(M+t*B)
  G=np.linalg.eigvalsh(Ms+t*B)
  print(t,'%.12g %.12g %.12g'%(G[0]-b*t,(G[0]-slope*t)/t**2,abs(H-G).max()),' '.join('%.5g'%sum(H**i-G**i) for i in range(1,6)))
 print('tr2(B),tr2(MB) diagnostic',np.sum(B*B),np.sum(M*B))
for i,B in [('swap',Bswap),('570',B570),('slope blind',Bflat),('nearest blind',Btrace)]:
 stats(i,B)
S=np.ones(N)-2*I
print('one flip orbit condition number',np.linalg.cond(S))
print('W-independent mask blind')
f=(-1.)**(V[:,0]==0)
assert np.all((f[:,None]*B570)*f==B570)
print('t=1 spectral discrepancy',abs(np.linalg.eigvalsh(M+B570)-np.linalg.eigvalsh(f[:,None]*M*f+B570)).max())
A=np.rint(6*I-8*M).astype(int)
row=np.zeros(N,dtype=int);row[0]=1
dist=np.zeros(N,dtype=int)-1
r=0
while (dist<0).any():
 hit=(row>0)&(dist<0)
 print('distance, count, number of shortest paths min max',r,hit.sum(),row[hit].min(),row[hit].max())
 dist[hit]=r
 row=row@A
 r+=1
print('field-dependent control')
Bd=I+M
k=.3
print('speeds',np.sqrt(1+E[[0,-1]]),'discrepancy',abs(np.linalg.eigvalsh(M+k*(I+M))-np.linalg.eigvalsh(Ms+k*(I+Ms))).max())
# squared splitting from single flip
for B in (Bswap,B570,Bflat,Btrace):
 b=B.sum(1).mean();D=B-b*I
 a=s@D@s/N
 h=U[:,1:].T@(s*(D@s))
 c=np.sum(h*h/E[1:])/N
 d=np.sum(D*D)/N
 lo,hi=N*(a*a+c*E[[1,-1]])/4
 print('average squared splitting and lower/upper estimates',d,lo,hi)
 assert lo<=d<=hi
# single trace functional recovery via one/double flips
K=np.linalg.matrix_power((7*I-8*M)/7,8)
assert K.min()>0
B=Bswap
L=K*B
def measured(signs):
 r=np.ones(N);r[signs]=-1
 return np.sum(L*r[:,None]*r)
t0=measured([])
t1=measured([0])
rec=np.array([(measured([0,j])-2*t1+t0)/(8*K[0,j]) for j in range(1,N)])
print('shifted moment minimum, maximum error from double flips',K.min(),abs(B[0,1:]-rec).max())
