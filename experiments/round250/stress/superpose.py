from core import *
from random import Random
from collections import defaultdict
import itertools,json
from pathlib import Path
rng=Random(800716)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def phase(p,x):return exp(1j*dot(p,x))
def neg(p):return tuple(-x for x in p)
def add(p,q):return tuple(x+y for x,y in zip(p,q))
def shift(x,i,d):
 y=list(x);y[i]+=d;return tuple(y)
def make(r,b,e):
 entries=[];expect=0
 for j in range(3):
  p=mode(r,b,e,tuple(rng.uniform(-2,2)for i in range(3)),(-1)**j)
  l,theta,v=features(r,b,e,p[1:])
  unit=[1.]if not r else cell(r,*p[1:3])[1][b]
  fourier=[sum(z*exp(-1j*tau*m*i/len(unit))for i,z in enumerate(unit))/len(unit) for m in range(len(unit))]
  amp=complex(rng.uniform(-1,1),rng.uniform(-1,1))
  a,B,c,d=clock(l,0)
  prev=(exp(1j*p[0])-a)/B
  expect+=2*free(l,0,amp,amp*prev,.2*e)/len(unit)
  for m,w in enumerate(fourier):
   u=shift(p,1,tau*m/len(unit))
   entries.append((u,w*amp*norm(l),v))
   if not r:entries.append((neg(u),(w*amp).conjugate()*norm(l),[x.conjugate() for x in v]))
 return entries,expect
def check(r,b,e):
 d=.2*e;H=4*d;scale=[H,d,d,d]
 modes,expect=make(r,b,e)
 terms=[]
 for p,u,v in modes:
  for q,w,g in modes:
   S,k,A,j,F=kernel(r,b,e,p,neg(q))
   terms.append((add(p,neg(q)),u*w.conjugate()*(2 if r else 1),S,A))
 actual=sum((a*S[0][0]).real for m,a,S,A in terms if hypot(*m)<1e-10)
 def sample(x,i,j):
  return sum((a*phase(m,x)).real*S[i][j] for m,a,S,A in terms)
 out=[];vmax=0
 for t in range(5):
  x=[rng.randrange(-10,11)for _ in range(4)]
  for j in range(4):
   # tensor components on the faces and edges centered at x + (e_i + e_j)/2
   center=shift(x,j,.5)
   div=sum((sample(shift(center,i,.5),i,j)-sample(shift(center,i,-.5),i,j))/scale[i]for i in range(4))
   vmax=max(vmax,abs(div)*d/expect)
  pos=sample(x,0,0)
  fields=[0j]*(len(modes[0][2]))
  for p,a,v in modes:
   for j,z in enumerate([1j*sin(p[0])]+v[1:]):fields[j]+=phase(p,x)*a*z
  formula=sum(abs(z)**2 for z in fields)*(2 if r else 1)/(2*H*H)
  old=sum((a*phase(m,x)).real*(S[0][0]-A[0][0]) for m,a,S,A in terms)
  out.append((pos/expect,abs(pos-formula)/expect,old/expect))
 return dict(r=r,b=b,e=e,energy=abs(actual/expect-1),balance=vmax,samples=out)
rows=[check(r,b,e) for r in range(3) for b in range(5 if r else 1) for e in (1,.5,.125,.03125)]
for key in ('energy','balance'):print(key,max(row[key]for row in rows))
s=[x for row in rows for x in row['samples']]
print(len(s),'min improved, error vs squares, min old',min(t[0]for t in s),max(t[1]for t in s),min(t[2]for t in s))
# Two standing waves centered at one site with opposite amplitudes. At t=0, y=0, y_- = y_+ ≠0.
e=1.;H=.8
a=mode(0,0,e,(.1,.2,.3));b=mode(0,0,e,(.52,1.,.25))
negative=-(cos(a[0])-cos(b[0]))**2/(2*H**2)
print('unimproved standing wave',negative)
Path('superposition.json').write_text(json.dumps(rows))
