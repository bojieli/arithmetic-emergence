from decimal import Decimal as D,getcontext
from pathlib import Path
import json
getcontext().prec=132
K=D('.20890894205034952');H=D(1);C=12*(1+K);r=D('.04');A=D('.05');gamma=D('.032')
def checker(t):return D('-.8')+D('.2')*D('35.209983648649875' if t%4 in (1,2) else '84.79318771573914').ln()
def geometry(N,magnetic):
 L=25*N+15
 phi=D(5).sqrt()
 Y=[K*e for e in [0,(5-phi)/2,(5+phi)/2,(5+phi)/2,(5-phi)/2]] if magnetic else [D(0)]*5
 size=5*L
 geom=[]
 for w in range(L):
  for x in range(5):
   i=w*5+x;V=Y[x]
   b=[5*w+(x+j)%5 for j in (-1,1)]
   l=[(i+5*j)%size for j in (-1,1)]
   H5=[(i+5*j)%size for j in (-5,5)]
   sh=[(i+5*j)%size for j in (-4,4)]
   geom.append((V,b+l,H5,[(k,j) for k,links in [(K,b),(K*D('.8'),l),(K*D('.2'),sh)] for j in links]))
 return geom
def init(N,geom,sign):
 z=[D(0)]*len(geom);p=z.copy()
 for x in range(5):
  p[x]=A;p[5*(10*N+1)+x]=A*sign
 return z,z,p,p
def step(state,geom,t,g=gamma):
 n,p,u,v=state
 z=D(0);sz=len(n)
 def lap(f):
  return [K*(4*f[i]-sum(f[j] for j in links))+H*(2*f[i]-sum(f[j] for j in long)) for i,(_,links,long,_) in enumerate(geom)]
 def filt(f):return [x-y/C for x,y in zip(f,lap(f))]
 ln,lu=lap(n),lap(u)
 S=[x-y/C for x,y in zip(n,ln)]
 inv=[1/(1+x*x).sqrt() for x in S]
 B=[x*y for x,y in zip(S,inv)]
 neutral=[z]*sz;charged=[z]*sz;f=checker(t)
 for i,(V,links,long,short) in enumerate(geom):
  x=u[i];s=S[i];b=B[i];q=inv[i]**3
  fc=2*b*V*x;E=V*x*x/2
  for weight,j in short:
   h=x-u[j]
   fc+=weight*(b+B[j])*h
   E+=weight*h*h/4
  F=z
  for weight,rng in ((K,links),(H,long)):
   for j in rng:
    h=s-S[j]
    F+=weight*((b+B[j])*h+q*h*h/2)
  neutral[i]=g*(F+q*E)-s**5
  charged[i]=2*x-v[i]+r*(f*x-lu[i]-V*x+g*fc)
 return ([2*x-y+r*(f*x-l+q) for x,y,l,q in zip(n,p,ln,filt(neutral))],n,charged,u),inv
def check(N,mag):
 geom=geometry(N,mag)
 plus=init(N,geom,1);minus=init(N,geom,-1)
 for t in range(N+1):
  assert plus[0]==minus[0]
  plus,inv=step(plus,geom,t)
  minus,_=step(minus,geom,t)
 diff=sum(b-a for a,b in zip(plus[0],minus[0]))
 target=r*gamma*D('.8')*K*A*A*(r*H)**(2*N)*sum(v**3 for v in inv[25*N:25*N+10])
 err=abs(diff/target-1)
 print(N,mag,float(diff),float(err),flush=True)
 assert err<D('1e-15')
 return dict(obs=str(diff),target=str(target),relative=str(err))
if __name__=='__main__':
 result={}
 for N in [1,4,8,16,32]:
  for m in [0,1]:result[f'{N}/{m}']=check(N,m)
 Path('exact.json').write_text(json.dumps(result,indent=1))
