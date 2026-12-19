from graph import *
def op(Y,x):return [sum(z*x[i]for i,z in r.items())for r in Y]
def apply(Y,x):
 v=x;out=[0.]*N
 for a in coefs:
  v=op(Y,v)
  out=[z+a*u for z,u in zip(out,v)]
 return out
def perp(n,p,x):
 groups={}
 for y,(r,j,w,b),v in branches(n,p):
  L=law(y)
  if abs(L)<1e-13:L=0.
  z,t,_=core.shape(L)
  a=core.clock(L,0)[0]
  def mode(l):return v[l[0]]*exp(1j*tau*(r*l[3]+j*l[1]+w*l[2])/5)/sqrt(125)
  d=sum(q*mode(sites[i]).conjugate()for i,q in enumerate(x)if q)
  R=groups.setdefault((r,j,w),[[0j]*5 for _ in times])
  for i,m in enumerate(times):
   y=d*(cos(m*t)+(a-z)*(sin(m*t)/sin(t)if t else m))
   for s0 in R5:R[i][s0]+=y*v[s0]
 out=[[0j]*N for _ in times]
 for (r,j,w),V in groups.items():
  for b,(l,h,t,f)in enumerate(sites):
   e=exp(1j*tau*(r*f+j*h+w*t)/5)/sqrt(125)
   for i,x in enumerate(V):out[i][b]+=e*x[l]
 return out
def norm(x):return sqrt(sum(abs(z)**2 for z in x))
times=(0,1,8,32)
R5=range(5)
print('n point max_error max_norm relative_spread4 relative_spread128')
for n,p in product([1,4,16,64],points):
 Y=graph(n,p)
 x=[0.]*N;idx0=idx(2,1,3,4);idx1=idx(3,1,3,4)
 x[idx0]=1.;x[idx1]=-1.
 modal=perp(n,p,x)
 err=[];amp=[];spread=[]
 # For this test previous tick is zero in the analytic solution, so use zero here too.
 v=[0.]*N
 for j in range(129):
  if j%4==0:
   amp.append(norm(x))
   if j//4 in times:
    w=modal[times.index(j//4)]
    err.append(norm([b-a for b,a in zip(w,x)])/max(1.,norm(x)))
    spread.append(sqrt(sum(abs(u)**2 for i,u in enumerate(x)if i not in [idx0,idx1]))/norm(x))
  if j<128:
   y=apply(Y,x)
   v,x=x,[core.G[j%4]*a-b-.04*c for a,b,c in zip(x,v,y)]
 print(n,points.index(p),*['%.9g'%z for z in [max(err),max(amp),spread[1],spread[-1]]])
 assert max(err)<1e-9
