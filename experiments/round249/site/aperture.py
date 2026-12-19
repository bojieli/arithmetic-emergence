"""Aperture confounds and geometric separation of line segments of possible records."""
from signals import *
from math import sqrt
from itertools import combinations
bank,H,_=matrix()
def sub(a,b):return [x-y for x,y in zip(a,b)]
def add(a,b,x):return [u+x*v for u,v in zip(a,b)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def clip(a):return max(0.,min(1.,a))
def norm2(a):return dot(a,a)
def nearest(c,d):
 z=norm2(d)
 t=clip(-dot(c,d)/z) if z else 0.
 return norm2(add(c,d,t))
def separation(x,y):
 # minimize ||c+t a+s b||₂² over the closed unit square
 c=sub(x[0],y[0]);a=x[1];b=[-v for v in y[1]]
 aa=norm2(a);bb=norm2(b);ab=dot(a,b)
 f=min(nearest(c,a),nearest(c,b),nearest(add(c,b,1),a),nearest(add(c,a,1),b))
 det=aa*bb-ab*ab
 if det>0:
  da=dot(c,a);db=dot(c,b)
  t=(ab*db-bb*da)/det;s=(ab*da-aa*db)/det
  if 0<t<1 and 0<s<1:f=min(f,norm2(add(add(c,a,t),b,s)))
 return sqrt(f)
def prep(v):return v[3:81]
def delta(key,kind):
 d,r,w,b=key
 return sub(bank[(d,1,w,b)],bank[key]) if kind==0 else H[key]
lines=[{key:(prep(bank[key]),[.75*x for x in prep(delta(key,h))]) for key in cases} for h in range(2)]
def margin(modes):
 pairs=[(min(separation(lines[h][k],lines[g][p]) for h in modes for g in modes),k,p) for k,p in combinations(cases,2)]
 print('aperture modes',modes,'closest',min(pairs),'Linf lower half-gap',min(pairs)[0]/(2*sqrt(78)))
 for tol in (1e-9,1e-7):
  confound={q for v,k,p in pairs if v<=2*tol*sqrt(78) for q in [k,p]}
  print('sufficient separation at',tol,len(cases)-len(confound))
for modes in [[0],[1],[0,1]]:margin(modes)
truth=[tuple(map(int,k[:4])) for k in rows('key.txt')]
values=rows('record.txt')
pickup=rows('pickup.txt')
truthx=rows('key.txt')
for kind in [0,1]:
 for beta in (.25,.75,1.):
  # Inputs are mixed before inference. Label comparisons are done afterwards.
  estimates=[]
  for y,p in zip(values,pickup):
   delta_y=sub(p[121:],y) if kind==0 else p[:121]
   mixed=prep(add(y,delta_y,beta))
   choices=[]
   for key in cases:
    a,b=lines[kind][key]
    q=sub(a,mixed)
    if nearest(q,b)<=1e-20:choices.append(key)
   estimates.append(choices)
  valid=[(q,k) for q,k,key in zip(estimates,truth,truthx) if key[-1]==0 and key[2] in W]
  print('mode beta',kind,beta,'correct wrong abstain',sum(q==[k] for q,k in valid),sum(len(q)==1 and q[0]!=k for q,k in valid),sum(len(q)!=1 for q,k in valid))
 # Explicit collision when the aperture is known to be full.
 collapsed={k:add(bank[k],delta(k,kind),1) for k in cases}
 groups={}
 for k,v in collapsed.items():groups.setdefault(k[:kind*2+1]+k[kind*2+2:],[]).append(v)
 print('collapsed groups',len(groups),'largest discrepancy',max(distance(a,b,0,120)for vs in groups.values() for a,b in combinations(vs,2)))
