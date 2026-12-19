from speed import *
def polynomial(x):
 k=core.K
 v=xy(2,corrected(x),corrected(x))[0][0]
 taps={0:common((x,x,0))+k*(2+v)}
 L={0:1.}
 for a in (1.,1/12,1/90):
  u={}
  for z,s in L.items():
   for t,y in ((0,2.),(-5,-1.),(5,-1.)):
    u[z+t]=u.get(z+t,0.)+y*s
  L=u
  for z,s in L.items():taps[z]=taps.get(z,0.)+a*B*s
 for i,h in zip(nodes,A):
  for d in (1,-1):
   j=d*(1-5*i)
   taps[j]=taps.get(j,0.)-k*h
 return taps
N=1024
coord=list(range(-N//2,N//2))
def centroid(u):
 a=[abs(x)**2 for x in u]
 return sum(x*y for x,y in zip(a,coord))/sum(a)
def apply(taps,u):
 z=u[-16:]+u+u[:16]
 out=[0.]*N
 for j,h in taps.items():
  out=[a+h*b for a,b in zip(out,z[16+j:])]
 return out
def evolve(x,w,width):
 taps=polynomial(x)
 _,_,y,d=next(b for b in speed(1,(x,x,w))if b[:2]==(2,0))
 assert abs(sum(a*exp(1j*w*j)for j,a in taps.items())-y)<1e-12
 theta=core.shape(law(y))[1]
 a,b,_,_=core.clock(law(y),0)
 x=[exp(1j*w*z-.5*(z/width)**2)for z in coord]
 old=[u*(exp(-1j*theta)-a)/b for u in x]
 for j in range(48):
  r=x;l=[0.]*N
  for factor in coefs:
   r=apply(taps,r)
   l=[v+factor*t for v,t in zip(l,r)]
  old,x=x,[core.G[j%4]*p-q-.04*m for p,q,m in zip(x,old,l)]
 pred=ratio(y)*d[2]*s.lattice.c*48
 return pred,centroid(x)
print('r w width expected centroid error')
for x,w in [(0.,.15),(pi/5,.42)]:
 errors=[]
 for width in (24,48):
  p,c=evolve(x,w,width)
  errors.append(abs(p-c))
  print(2,w,width,p,c,errors[-1],flush=True)
 assert p*c>0 and errors[-1]<errors[0]
