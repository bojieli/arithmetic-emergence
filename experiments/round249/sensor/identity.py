from formula import *
def alt(K,m,t,H,s):
 k=K/64;J=1+K-k;C=12*(1+K)
 dims=(24,12,20)
 def neighbors(i):
  for ax,n in enumerate(dims):
   for radius in [1,4,5]:
    for sign in [-1,1]:
     p=list(i);p[ax]=(p[ax]+sign*radius)%n
     yield tuple(p),radius
 o=(0,0,0)
 alpha={o:.5}
 for i,d in neighbors(o):
  if d!=4:alpha[i]=(k if d==1 else J)/C
 weight={1:k*(.8+.2*s),4:.2*k*(1-s),5:J*s}
 out=[0.]*len(H)
 for i,a in alpha.items():
  L=sum(weight[d]*((m-1)*((i==o)-(j==o))**2+(a-alpha.get(j,0))**2)for j,d in neighbors(i))
  for p,h in enumerate(H):
   x=t*h*a/m;f=1/sqrt(1+x*x)
   out[p]+=D*h/(2*m)*L*x*f*(2+f*f)
 return out
def angle(x,y):
 a=sum(u*v for u,v in zip(x,y))/sum(u*u for u in x)
 return dist([u*a for u in x],y)/hypot(*y)
print('max column error',max(abs(a-b) for K in [.17,.21,.25] for m in range(1,13)for t in [.8,1.,1.2]for s in [0,1]for a,b in zip(alt(K,m,t,H,s),columns(geometry(K),m,t,H)[s])))
for m in [1,6,12]:
 for scale in [1,.01]:
  x,y=columns(geometry(.21),m,1.,[h*scale for h in H])
  print('m',m,'scale',scale,'sin(angle)',angle(x,y),'norms',hypot(*x),hypot(*y))
