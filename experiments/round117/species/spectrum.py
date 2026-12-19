"""Fold the full five-counter tangent law, then test the full real-space cell separately."""
from itertools import product
from fractions import Fraction as F
from math import *
from pathlib import Path
import json
from eig import full,harper
h=.2
tau=.04
k0=.20890894205034952
eta=1.003521721648241
C=12*(1+k0)
S=2+eta+1/eta
A=tau*S*(S-2)*2/.64
c=sqrt(A*(1+k0))
a=(5-sqrt(5))/2
b=5-a
def temporal(l):
 t=tau*l
 u=t*(S-2-t)*(2*S-(S+2)*t+t*t)/2
 assert -1e-12<=u<=2
 theta=2*asin(sqrt(u/2))
 du=tau*(S-2*t)*(S-2-S*t+t*t)
 return theta/.8,du/(.8*sin(theta)) if l else inf
def weight(e):
 return k0*e**2,1+k0-k0*e**2
def tw(r,x,y):
 return harper(r,x,y)[0]
def sc(k):
 return 4*sin(.5*k)**2
def neutral(n,k):
 q=[ki+2*pi*ni/5 for ki,ni in zip(k,n)]
 return sum(sc(f) for f in q),[2*sin(f) for f in q]
def charged(r,t,j,k):
 v=5*t**4-30*t**2+15-10*cos(2*pi*r/5)
 z=k[2]+2*pi*j/5
 return 4-t+sc(z),[10*sin(5*k[i])/v for i in (0,1)]+[2*sin(z)]
def spatial(k):
 for n in product(range(-2,3),repeat=3):
  yield (0,*n),1,*neutral(n,k)
 for r in (1,2):
  for i,t in enumerate(tw(r,*k[:2])):
   for j in range(-2,3):
    yield (r,i,j),10,*charged(r,t,j,k)
bare={n:l for n,w,l,d in spatial([0]*3)}
def mass(n):return sqrt(A*k0*bare[n])
def spectral_catalog():
 # The isolated special positive root is exactly (3 ± sqrt(5))/2.
 # Its product relation t²=3t−1 gives P(t)−4=0 with
 # 15−10 cos(2πr/5)=10+5t evaluated at that root.
 levels={}
 def add(y,key,m,lo,hi):
  group=levels.setdefault(key,dict(labels=[],count=0,lo=lo,hi=hi))
  assert group['lo']==lo and group['hi']==hi
  group['labels'].append((y,m))
  group['count']+=m
 root5=[F('2.23606797749'),F('2.23606797751')]
 assert root5[0]**2<5<root5[1]**2
 def span(i,j):
  bounds=[(i*(5-x)+j*(5+x))/2 for x in root5]
  return min(bounds),max(bounds)
 for i in range(4):
  for j in range(4-i):
   add('neutral',(i,j),comb(3,i)*comb(3-i,j)*2**(i+j),*span(i,j))
 for r in (1,2):
  upper=None
  for z,t in enumerate(tw(r,0,0)):
   l=F(round(t*10**9)-2,10**9)
   u=l+F(4,10**9)
   assert upper is None or l>upper
   upper=u
   polys=lambda x:[x**5-10*x**3+(15-10*(sgn*rt-1)/4)*x-4
                     for rt in root5 for sgn in [(1 if r==1 else -1)]]
   assert max(polys(l))<0<min(polys(u)) or max(polys(u))<0<min(polys(l))
   special=((r,z) in [(1,2),(2,4)])
   if special:
    for v in root5:assert l<(3+(1 if r==2 else -1)*v)/2<u
   for i,j,m in [(0,0,10),(1,0,20),(0,1,20)]:
    label='r±%d band%d axial%d'%(r,z+1,i+2*j)
    if special:
     ij=(i+(r==2),j+(r==1))
     add(label,ij,m,*span(*ij))
    else:
     low,high=span(i,j)
     add(label,label,m,4-u+low,4-l+high)
 groups=sorted(levels.values(),key=lambda g:g['lo'])
 for x,y in zip(groups,groups[1:]):assert x['hi']<y['lo']
 assert len(groups)==34 and sum(g['count'] for g in groups)==625
 vals=sorted(l for n,w,l,v in spatial([0]*3) for _ in range(w))
 out=[]
 for g in groups:
  chunk,vals=vals[:g['count']],vals[g['count']:]
  l=sum(chunk)/len(chunk)
  assert float(g['lo'])-1e-13<=l<=float(g['hi'])+1e-13
  out.append(dict(ell=l,mass=sqrt(A*k0*l),count=g['count'],members=g['labels']))
 return out
def response():
 out=[]
 for r in (1,2):
  t,V=harper(r,0,0)
  for i,v in enumerate(V):
   out.append(dict(r=r,band=i+1,l=4-t[i],uniform=abs(sum(v))**2/5,
                   point=abs(v[0])**2))
 return out
def check_full():
 out=[]
 for e,k in [(1,[0]*3),(1,[.17,-.26,.31]),(.125,[.01,.02,-.038]),(1/256,[.0009,-.0007,.001])]:
  K,W=weight(e)
  base=W*sum(sc(5*x) for x in k)
  for q in [0,1,2]:
   vals=full(q,k,K,W)
   exp=sorted((base+K*l) for n,w,l,_ in spatial(k) if q or not n[0] for _ in range(w if q else 5))
   assert len(exp)==len(vals)==625
   err=max(abs(x-y) for x,y in zip(exp,vals))
   count=sum(abs(x)<1e-11 for x in vals)
   assert err<1e-10
   if not any(k):assert count==(1 if q else 5)
   out.append(dict(e=e,q=q,k=k,error=err,zero=count))
 return out
def summarize(e,p):
 K,W=weight(e)
 k=[h*e*x for x in p]
 p2=sum(x*x for x in p)
 base=W*sum(sc(5*x) for x in k)
 grad=[10*W*sin(5*x) for x in k]
 test={}
 for n,w,l,g in spatial(k):
  lam=base+K*l
  freq,dw=temporal(lam)
  H=freq/e
  v=[h*dw*(u+K*z) for u,z in zip(grad,g)]
  M=mass(n)
  E0=M*M+c*c*p2
  V=[c*c*x/sqrt(E0) for x in p]
  long=sum(x*y for x,y in zip(v,p))/p2
  perp=[x-long*y for x,y in zip(v,p)]
  errors=(abs(H*H/E0-1),dist(v,V)/c,hypot(*perp)/c)
  labels=['charged' if n[0] else 'neutral']
  if not n[0] and not any(n):labels.append('smooth')
  if n[0] and n[1:]==(4,0):labels.extend(['first_pair','r%d'%n[0]])
  if n[0] and n[2]==0:labels.append('charged_j0')
  for group in labels:
   stat=test.setdefault(group,dict(count=0,e2=0.,velocity=0.,transverse=0.))
   stat['count']+=w
   for key,val in zip(['e2','velocity','transverse'],errors):
    if val>stat[key]:stat[key]=val;stat[key+'_mode']=n
 return test
def maximum(samples,group,key):
 return max(s['stats'][group][key] for s in samples)
def scan():
 out=[]
 for j in range(13):
  e=2**-j
  samples=[]
  for norm in [.35,1.1,2]:
   for am in [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(2,-3,6)]:
    p=[norm*x/hypot(*am) for x in am]
    samples.append(dict(norm=norm,direction=am,stats=summarize(e,p)))
  peaks={g:{k:maximum(samples,g,k) for k in ('e2','velocity','transverse')} for g in samples[0]['stats']}
  out.append(dict(e=e,samples=samples,maxima=peaks))
 return out
def main():
 catalog=spectral_catalog()
 high=(pi/.8-temporal(C)[0])
 masses=max(g['mass'] for g in catalog)
 obs=response()
 checks=check_full()
 scan_all=scan()
 print('A,c,upper,fold,cutoff,full',A,c,masses,high,high/masses,max(x['error'] for x in checks))
 for g in catalog:
  if len(g['members'])>1:print(g)
 print(obs)
 for s in scan_all:
  print(s['e'],*[format(s['maxima'][g][k],'.5g') for g in ['smooth','first_pair','charged','neutral'] for k in ['e2','velocity','transverse']])
 Path('spectrum.json').write_text(json.dumps(dict(A=A,c=c,upper=masses,fold_gap=high,fold_epsilon=high/masses,levels=catalog,detector=obs,full=checks,scan=scan_all),indent=1)+'\n')
if __name__=='__main__':main()
