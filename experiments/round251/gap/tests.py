from check import *
# Real projector by direct powers. Compare to Hermitian eigenspace output.
def test5(r):
 worst=0.;mismatch=0.
 for m,n in itertools.product(range(9),repeat=2):
  x=tau*m/9;y=tau*n/9
  E,V=eig(5,r,x,y,vec=True)
  for j,t in enumerate(E):
   worst=max(worst,abs(poly(r,t)-2*cos(5*x)-2*cos(5*y)))
   for h in range(5):
    w=[float(i==h) for i in range(5)]
    for l,s in enumerate(E):
     if j==l:continue
     z=cmath.exp(-1j*x)
     w=[(z*w[(i+1)%5]+z.conjugate()*w[i-1]+(2*cos(y+r*tau*i/5)-s)*w[i])/(t-s)for i in range(5)]
    mismatch=max(mismatch,max(abs(u-V[j][i]*V[j][h].conjugate())for i,u in enumerate(w)))
 assert max(worst,mismatch)<1e-10
 print('five',r,'determinant','%.6g'%worst,'projector','%.6g'%mismatch)
def cuts(r,N):
 j=1 if r==1 else 0
 X=[eig(5,r,tau*m/N,tau*m/N,vec=True)[1][j]for m in range(N)]
 def fourier(n):
  F=[cmath.exp(-1j*n*tau*m/N)/N for m in range(N)]
  return sqrt(sum(abs(sum(w*v[a]*v[b].conjugate() for w,v in zip(F,X)))**2 for a,b in itertools.product(range(5),repeat=2)))
 a=[20,40,60,80] if r==1 else [40,80,120,160]
 f=list(map(fourier,a))
 print('cut',r,N,'modes',*a,'Frobenius',*['%.7g'%t for t in f],'two_point_rate','%.8g'%(log(f[-2]/f[-1])/(a[-1]-a[-2])))
 return f
for r in [1,2]:
 test5(r)
 A=cuts(r,1024);B=cuts(r,2048)
 assert max(abs(a-b)for a,b in zip(A,B))<1e-13
print('primitive25 n delta min_projector_change max_projector_change sampled_min_circle_separation_over_k')
for n in [8,32,128,512]:
 k=.20890894205034952/n**2;h=1+.20890894205034952-k
 d=k/h
 dist=[]
 for r in range(1,13):
  if r%5==0:continue
  a,b=[eig(25,r,pi/25+t,0,k,h,True)[1][-1]for t in [-d,d]]
  dist.append(sqrt(1-abs(sum(x.conjugate()*y for x,y in zip(a,b)))**2))
 assert min(dist)>.8
 sep=min(abs(4*h*sin(pi/5)*cmath.sin(5*d*cmath.exp(1j*tau*j/256))) for j in range(256))
 assert sep>11*k
 print(n,*['%.10g'%t for t in [d,min(dist),max(dist),sep/k]])
