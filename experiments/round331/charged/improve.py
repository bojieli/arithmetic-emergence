from positive import *
def improve(n,r,p,q,i,j,s0,s1):
 A=[gram(n,r,p,a)for a in range(5)]
 v=A[i][1];w=mode(n,r,q,j)[1]
 x=s0*mode(n,r,p,i)[4];y=s1*mode(n,r,q,j)[4]
 K=[2*sin((y-x)/2),*(2*sin((b-a)/2)for a,b in zip(p,q))]
 vals={0:0j}
 # Hold input Cauchy amplitudes fixed while shifting individual columns of the spatial symbol.
 for b in range(1,8):
  Q=tuple(z if b&(1<<k) else P for k,(P,z)in enumerate(zip(p,q)))
  vals[b]=0j
  for m in range(5):
   Z=gram(n,r,Q,m)
   u,t=coeff(r,A[i],Z)
   vals[b]+=.5*(sin(x)*sin(y)*u+t)*inner(Z[1],w)
 D=[[0j]*4 for _ in range(4)]
 for a in [1,2,3]:
  D[a][a]=vals[1<<(a-1)]/K[a]**2
  for b in range(1,a):
   h=1<<(a-1);l=1<<(b-1)
   M=vals[h+l]-vals[h]-vals[l]
   if a==2:M+=vals[7]-sum(vals[k]for k in (3,5,6))+sum(vals[k]for k in (1,2,4))
   D[a][b]=D[b][a]=M/(2*K[a]*K[b])
 T=[[0j]*4 for _ in range(4)]
 for a in range(1,4):
  for b in range(1,4):
   T[0][0]+=D[a][b]*K[a]*K[b]
   T[a][0]-=D[a][b]*K[b]*K[0]
   T[0][a]=T[a][0]
   T[a][b]=D[a][b]*K[0]**2
 err=max(abs(inner(K,t))for t in T)
 return abs(T[0][0]-vals[7]),err,abs(T[0][0])
if __name__=='__main__':
 rng=Random(331)
 print('n r samples max_density_diff max_div max_change')
 for n,r in product([1,4,16,64],[1,2]):
  res=[]
  for i,j in product(range(5),repeat=2):
   p=tuple(rng.random()-.5 for _ in range(3));q=tuple(rng.random()-.5+(tau*j/5 if l==0 else 0.)for l in range(3))
   res.append(improve(n,r,p,q,i,j,rng.choice([1,-1]),rng.choice([1,-1])))
  mx=[max(y)for y in zip(*res)]
  print(n,r,len(res),*['%.10g'%a for a in mx])
  assert max(mx[:2])<1e-8
