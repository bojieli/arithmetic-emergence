from config import *
from decimal import Decimal as D, getcontext
from functools import lru_cache
from array import array
import random
getcontext().prec=40
h=D('.2')
sqrt5=D(5).sqrt()
steps=(-5,-4,-1,1,4,5)
edges=[(axis,j) for axis in range(3) for j in steps]
trans=[(a,j) for a,j in edges if a!=2 and abs(j)!=5]
def field(key):
 n,d=cases[key]
 assert 'projected %d %d %d'%(n,d,d*280) in Path(key+'.log').read_text()
 q=array('d');q.frombytes(Path(key+'.bin').read_bytes())
 if sys.byteorder!='little':q.byteswap()
 assert len(q)==4*4*25*21*21
 def get(r):
  @lru_cache(None)
  def p(t,x,y,z):
   assert 0<=t<4 and abs(x)<=12 and abs(y)<=10 and abs(z)<=10
   k=12+x+25*(10+y+21*(10+z+21*(r+4*t)))
   b=D(q[k])
   return D('.032')*b/(1+b*b).sqrt()
  return p
 return get
def constant(S):
 b=D(S)
 p=D('.032')*b/(1+b*b).sqrt()
 return lambda *args:p
def move(site,a,j):
 x=list(site);x[a]+=j
 return tuple(x)
def infer(r):
 u=1-r.sqrt()
 return u/(D('1.6')+(D('2.56')-D('2.72')*u).sqrt())
def pulse(d,P,x):
 K=D(str(K0))/d**2
 H=1+D(str(K0))-K
 center=(x,0,0)
 @lru_cache(None)
 def weight(t,i,j,step):
  if abs(step)==5:return H
  return K*(int(abs(step)==1)-(D('.8') if abs(step)==1 else D('.2'))*(P(t,*i)+P(t,*j)))
 # Compute only the causal diamond of the projected observation
 ring=[{center}]
 for _ in range(2):ring.append({move(i,a,j) for i in ring[-1] for a,j in edges}|ring[-1])
 zero=[D(0)]*5
 q=old={center:[D(2)]+[D('-.5')]*4}
 for t in range(4):
  new={}
  for i in ring[min(t+1,3-t)]:
   u=q.get(i,zero)
   f=[D(str(fp(t)))*y for y in u]
   for a,j in edges:
    l=move(i,a,j)
    if i not in q and l not in q:continue
    w=weight(t,i,l,j)
    m=i[0]*j if a==1 else 0
    v=q.get(l,zero)
    for z in range(5):f[z]+=w*(v[(z+m)%5]-u[z])
   new[i]=[2*s-p+h*h*y for s,p,y in zip(u,old.get(i,zero),f)]
  old,q=q,new
 u=q[center]
 obs=(u[1]+u[4]-u[2]-u[3])/sqrt5
 pred=0
 for a in (0,1):
  for j in (-4,-1,1,4):
   for k in (-4,-1,1,4):
    chain=sqrt5*h**8/2
    i=center
    for t,step in enumerate((j,k,-j,-k)):
     l=move(i,(a+t)%2,step)
     chain*=weight(t,i,l,step)
     i=l
    pred+=chain
 assert abs(obs-pred)<D('1e-25')
 ref=4*sqrt5*h**8*K**4
 p=infer(obs/ref)
 rms=(1-2*p).sqrt()-1
 E=[D(z)**2 for z in soft]
 w=sum(v*sum(weight(t,center,move(center,a,j),j) for a,j in trans) for t,v in enumerate(E))/sum(E)
 target=(w/(4*K)).sqrt()-1
 rel=abs(rms/target-1) if target else None
 return dict(obs=float(obs),ref=float(ref),pred=float(pred),difference=float(abs(obs-pred)),
  contrast=float(obs-ref),p=float(p),estimate=float(rms),target=float(target),relative=float(rel) if rel!=None else None,
  tolerable=float(abs(obs-ref)*sqrt5/20),tolerable_pair=float(abs(obs-ref)*sqrt5/20/D(2).sqrt()))
def noisy(row,rng):
 out={}
 for s in [1.e-16,1.e-14,1.e-12]:
  sig=s*2/sqrt(5)
  valid=right=accurate=0
  for _ in range(2000):
   ratio=(row['obs']+rng.gauss(0,sig))/row['ref']
   if ratio<=0:continue
   u=1-sqrt(ratio)
   if 2.56-2.72*u<0:continue
   p=u/(1.6+sqrt(2.56-2.72*u))
   if p>.5:continue
   valid+=1
   estimate=sqrt(1-2*p)-1
   right+=estimate*row['target']>0
   accurate+=abs(estimate/row['target']-1)<=.1
  out[str(s)]=[valid,right,accurate]
 return out
