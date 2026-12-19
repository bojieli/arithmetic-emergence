from config import *
from pathlib import Path
import json,math
a=1+.04*fp(0)
rho=.25*(1+1/a)**2
alpha=rho*(1+a*a)/2;beta=rho*(1+a**3)/2
W=1+K
assert abs((1+.04*fp(1))*a-1)<1e-13
def projected(r):
 mu,_,_,_,c=mode(r,0,1)
 h=[x*x for x in c];b=[K/4*((v-c[j-1])**2+(v-c[(j+1)%5])**2+4*v*v*(1-math.cos(2*math.pi*r*j/5))) for j,v in enumerate(c)]
 def proj(x):return [sum(u*(math.sqrt(2)*math.cos(2*math.pi*l*j/5) if l else 1.) for j,u in enumerate(x))/5 for l in range(3)]
 B,H=proj(b),proj(h)
 assert abs(2*B[0]/H[0]-mu)<1e-13
 return mu,B,H
m1,b1,h1=projected(1);m2,b2,h2=projected(2)
nu=[2*K*(1-math.cos(2*math.pi*l/5)) for l in range(3)]
params=dict(alpha=alpha,beta=beta,rho=rho,W=W,K=K,mu1=m1,mu2=m2,nu=nu,emission=[b1,[.5*W*t for t in h1]],reception=[[4*t/h2[0] for t in b2],[t/h2[0] for t in h2]],detector=math.sqrt(alpha*m2))
def moments(n=20000):
 x=y=0
 for i in range(n):
  r=(i+.5)*3/n;g=math.exp(-.5*r*r);t=1.;d=0.
  if r>2.5:t=.5+.5*math.cos(2*math.pi*(r-2.5));d=-math.pi*math.sin(2*math.pi*(r-2.5))
  x+=(r*g*t)**2;y+=(r*g*(d-r*t))**2
 return y/x/144
G=moments();assert abs(G-moments(40000))<1e-11
params['G']=G;cases=[]
for L in (120,150):
 for density,sub in [(1,4),(2,4),(4,4)]+([(2,8)] if L==150 else []):
  for index in range(7):
   match='fraction' if index<=3 else 'absolute'
   c=math.sqrt(W if index<=3 else .04*(25+K))
   frac=.2*(index if index<=3 else index-3)
   v=c*frac;omega=math.sqrt(alpha*m1/(1-v*v/(alpha*W)));k=v*omega/(alpha*W)
   cases.append(dict(side=L,scale=density,sub=sub,index=index,match=match,speed=v,fraction=frac,k=k,omega=omega,bond=(m1+W*G)/(m1+W*(G+k*k)),clock=1-v*v/W,constant=1.))
Path('design.json').write_text(json.dumps(dict(params=params,cases=cases),indent=2)+'\n')
