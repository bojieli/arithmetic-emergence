import os,sys,json,itertools,cmath
for var in ['VECLIB_MAXIMUM_THREADS','OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS']:os.environ[var]='1'
sys.dont_write_bytecode=True
sys.path.insert(0,'../../round250/stress')
import core
from math import sqrt,pi,sin,cos
from random import Random
c2=core.shape(0)[2]**2*(1+core.K)/.8**2
c=sqrt(c2)
idx=range(4)
def mat(op):return [[op(i,j) for j in idx]for i in idx]
def add(A,B,scale=1):return mat(lambda i,j:A[i][j]+scale*B[i][j])
def norm(A):return max(abs(z) for row in A for z in row)
def diff(A,B):return norm(add(A,B,-1))
def units(A):return mat(lambda i,j:A[i][j]/c**((i>0)+(j>0)))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def div(A,K):return max(abs(sum(K[i]*A[i][j] for i in idx))for j in idx)
def improvement(K,mult=1):
 return mat(lambda i,j:mult*c2**2/4*((i==j)*dot(K[1:],K[1:])-K[i]*K[j])if i*j else 0.)
def filt(x):
 a=1.
 for t in x:a*=(1+2*cos(t)+2*cos(2*t))/5
 return a**4
def kg(p,q,m2):
 metric=[1,-1,-1,-1]
 h=sum(metric[i]*p[i]*q[i]for i in idx)
 return mat(lambda i,j:((i==j)*metric[i]*(h+m2)-p[i]*q[j]-p[j]*q[i])/2)
def block(t,V):return (t,*[-c*x for x in V])
def mass(r,b,v):
 s=core.cell(r,0.,0.)[0][b]if r else sum(2-2*cos(t)for t in v[:2])
 return core.shape(0)[2]**2/.8**2*core.K*(s+2-2*cos(v[2]))
boost=[.32,-.21,.17]
g=1/sqrt(1-dot(boost,boost))
B=mat(lambda i,j: g if i==j==0 else -g*boost[i+j-1] if i*j==0 else (i==j)+(g-1)*boost[i-1]*boost[j-1]/dot(boost,boost))
def lv(x):return tuple(dot(r,x) for r in B)
def lt(T):return mat(lambda i,j:sum(B[i][a]*B[j][b]*T[a][b]for a in idx for b in idx))
def spatial_key(p,h,v):
 return tuple(-x*h/c+t for x,t in zip(p[1:],v))
def compare(r,b,n,v,p,q,on=True):
 h=.2/n
 def wave(p,v):
  x=spatial_key(p,h,v)
  return core.mode(r,b,1/n,x,-1 if p[0]>0 else 1)if on else (p[0]*4*h,*x)
 u=wave(p,v);w=wave(q,[-x for x in v])
 S,K,_,_,F=core.kernel(r,b,1/n,u,w)
 delta=improvement(K); m=filt([x+y for x,y in zip(u[1:],w[1:])])
 fixed=add(S,delta)
 return [units(S),units(fixed),units(add(S,delta,-1)),units(add(S,delta,m))],div(fixed,K)
def grid(n):
 p0=[.51,.13,-.32];q0=[.18,-.37,.62]
 stats={}
 def keep(k,v):stats[k]=max(stats.get(k,0),v)
 count=0
 for r in range(5):
  for b in range(5 if r else 1):
   for v in [(0.,0.,0.),(2*pi/5,-4*pi/5,2*pi/5)]:
    m=mass(r,b,v)
    for s,t in itertools.product([1,-1],repeat=2):
     p=block(s*sqrt(m+c2*dot(p0,p0)),p0)
     q=block(t*sqrt(m+c2*dot(q0,q0)),q0)
     target=kg(p,q,m)
     T,d=compare(r,b,n,v,p,q);U,d2=compare(r,b,n,v,lv(p),lv(q))
     keep('div',max(d,d2))
     for name,Y,Z in zip(('raw','fixed','wrong','filtered'),T,U):
      keep(name,diff(Y,target));keep('boost_'+name,diff(lt(Y),Z))
     keep('analytic_boost',diff(kg(lv(p),lv(q),m),lt(target)))
     count+=1
    p=block(.75,p0);q=block(-.64,q0)
    T,_=compare(r,b,n,v,p,q,False)
    rem=sum(m-x[0]**2+dot(x[1:],x[1:])for x in (p,q))/4
    D=mat(lambda i,j:0 if i!=j else (-rem if i==0 else rem))
    keep('off_unmatched',diff(T[1],kg(p,q,m)))
    keep('off_remainder_error',diff(T[1],add(kg(p,q,m),D)))
 return dict(n=n,pairs=count,**stats)
def stencil():
 # Real-space differences on a Fourier product of unit magnitude.
 rng=Random(268199)
 out=dict(sym=0,div=0,staggered=0,flux_change=0,permutation=0)
 for rep in range(100):
  x=[rng.uniform(-6,6)for j in idx];h=.2
  k=[2*sin(y/2)/h for y in x]
  M=improvement(k)
  out['sym']=max(out['sym'],diff(M,mat(lambda i,j:M[j][i])))
  out['div']=max(out['div'],div(M,k))
  out['flux_change']=max(out['flux_change'],*map(abs,M[0]))
  for axes in itertools.permutations([1,2,3]):
   axis=(0,*axes)
   signs=[1,*[rng.choice([-1,1])for i in axes]]
   rot=improvement([k[j]*s for j,s in zip(axis,signs)])
   cmp=mat(lambda i,j:signs[i]*signs[j]*M[axis[i]][axis[j]])
   out['permutation']=max(out['permutation'],diff(rot,cmp))
  for i,j in itertools.product(range(1,4),repeat=2):
   z=cmath.exp(.5j*(x[i]+x[j]))*M[i][j]
   if i!=j:
    a=(cmath.exp(1j*x[i])-1)*(cmath.exp(1j*x[j])-1)
   else:
    a=cmath.exp(1j*x[i])*sum(2-2*cos(x[t])for t in range(1,4)if t!=i)
   out['staggered']=max(out['staggered'],abs(z-a*c2**2/(4*h*h)))
 return out
if __name__=='__main__':
 results=[grid(n)for n in [4,8,16,32,64,128]]
 print(json.dumps(dict(c=c,grid=results,stencil=stencil()),indent=2))
