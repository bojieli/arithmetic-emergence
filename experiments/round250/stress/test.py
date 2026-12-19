from core import *
from random import Random
from collections import defaultdict
import json
from pathlib import Path
rng=Random(25401)
worst=defaultdict(float);counts=defaultdict(int)
def record(tag,v):
 assert v>=0
 worst[tag]=max(worst[tag],v);counts[tag]+=1
def rows():
 for r in range(3):
  for b in range(5 if r else 1):
   for e in [1,.5,.125,.03125]:
    for _ in range(10):
     sample=lambda:tuple(rng.uniform(-pi,pi)for i in range(3))
     yield r,b,e,sample(),sample()
def check(S,k,A,j,F,off):
 v=hypot(*k)
 for label,Q in [('total',S),('improvement',A)]:
  div=[sum(k[i]*Q[i][m]for i in range(4)) for m in range(4)]
  scale=max(1e-30,v*hypot(*(u for row in Q for u in row)))
  record('symmetry',max(abs(Q[i][m]-Q[m][i])for i in range(4) for m in range(4))/max(1,scale))
  key=label+(' forced' if off else ' free')
  record(key,hypot(*(u-(F*z/4 if off and label=='total' else 0) for u,z in zip(div,j)))/scale)
  if off and label=='total':record('ignoring source',hypot(*div)/scale)
def energy(l,h,phase):
 x=rng.uniform(-1,1);p=rng.uniform(-1,1)
 a,b,c,d=clock(l,phase)
 u=a*x+b*p;v=d*x-b*p
 ref=free(l,phase,x,p,h)
 w=(x*x-u*v)/(32*h*h)
 if abs(ref)>1e-11:
  record('energy',abs(norm(l,phase)**2*w/ref-1))
  record('omitting normalization',abs(w/ref-1))
for r,b,e,P,Q in rows():
 p=mode(r,b,e,P);q=mode(r,b,e,Q,rng.choice([-1,1]))
 h=.2*e
 l,t,v=features(r,b,e,P)
 for phase in range(4):energy(l,h,phase)
 S,k,A,j,f=kernel(r,b,e,p,q)
 check(S,k,A,j,f,False)
 _,_,w=features(r,b,e,Q)
 alt=(sum((a*z).real for a,z in zip(v[1:],w[1:]))-sin(p[0])*sin(q[0]))/(2*(4*h)**2)
 record('square identity',abs(S[0][0]-alt)*h*h)
 check(*kernel(r,b,e,p,(q[0]+.123,*Q)),True)
 S,k,A,j,f=kernel(r,b,e,p,tuple(-a for a in p))
 for i in range(3):
  def sample(d):
   y=list(P);y[i]+=d
   return features(r,b,e,y)[1]
  tstep=2e-5
  vel=(sample(-2*tstep)-8*sample(-tstep)+8*sample(tstep)-sample(2*tstep))/(48*tstep)
  record('velocity',abs(S[0][i+1]/S[0][0]-vel))
for l in [0.,12*(1+K)]:
 for phase in range(4):energy(l,.2,phase)
print(dict(worst))
Path('results.json').write_text(json.dumps(dict(worst=worst,counts=counts),indent=1))
