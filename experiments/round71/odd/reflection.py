"""Counterexamples to identifying a signed product from one x parity."""
from pathlib import Path
import json,math,cmath
from run import load
# Reduced cell test with same graph degree, arithmetic twist and time step.
mx,my,mw=10,25,10
coords=[(x,y,w,z) for w in range(mw) for y in range(my) for x in range(mx) for z in range(5)]
def index(x,y,w,z):return ((w%mw*my+y%my)*mx+x%mx)*5+z%5
def move(i,d,k):
 x,y,w,z=coords[i]
 return (index(x+k,y,w,z),index(x,y+k,w,z+x*k),index(x,y,w+k,z))[d]
moves=[(d,k) for k in (-1,1,-5,5) for d in (0,1,2)]
neighbors=[[move(i,d,k) for d,k in moves] for i in range(len(coords))]
checks=0
for sx,sy in [(-1,1),(1,-1),(-1,-1)]:
 perm=[index(sx*x,sy*y,w,sx*sy*z) for x,y,w,z in coords]
 for i in range(len(coords)):
  for d,k in moves:
   assert perm[move(i,d,k)]==move(perm[i],d,k*(sx,sy,1)[d])
   checks+=1
def update(u,p):
 out=[]
 for x,y,n in zip(u,p,neighbors):
  f=.25*sum(u[j]-x for j in n[:6])+sum(u[j]-x for j in n[6:])+x*(-1+.1*math.log(max(x*x,1e-100)))
  out.append(2*x-y+.04*f)
 return out
def evolve(b,mode):
 u=[];p=[];A=[]
 for x,y,w,z in coords:
  e=math.exp(-.002*(math.remainder(x,mx)**2+math.remainder(y,my)**2+math.remainder(w,mw)**2))
  p.append(.8*e);u.append(e*(.73+.01*math.cos(math.tau*(z-b*y)/5)))
  ae=math.cos(math.tau*x/5)*math.sin(math.tau*y/25)
  ao=math.sin(math.tau*x/5)*math.sin(2*math.tau*y/25)
  A.append(.01*e*(ae if mode=='even' else ao if mode=='odd' else ae+ao))
 for t in range(12):
  if t==2:u=[x+y for x,y in zip(u,A)]
  u,p=update(u,p),u
 return [sum((u[index(x,y,w,z)]-u[index(x,-y,w,z)])*math.cos(math.tau*z/5) for x in range(-4,5) for z in range(5)) for w in range(mw) for y in (5,10)]
checks_tiny=[]
for m in ['even','odd','both']:
 x=evolve(1,m);y=evolve(-1,m)
 d=max(abs(a-b) for a,b in zip(x,y));s=max(abs(a+b) for a,b in zip(x,y))
 if m=='even':assert d<1e-10 and s>1e-9
 if m=='odd':assert s<1e-10 and d>1e-9
 if m=='both':assert min(s,d)>1e-9
 checks_tiny.append(dict(mode=m,difference=d,sum=s))
# Quantify even and odd contributions to the imaginary part on R71 primary records.
r=json.loads(Path('results.json').read_text())['panels'];out=[]
for panel in r:
 for blank in (0,1):
  d={(x['a'],x['b'],x['t']):x for x in panel['records'] if x['offset']==0 and x['blank']==blank}
  both=opposed=oriented=0;total=0
  for a in range(1,5):
   for b in (1,2):
    for t in range(36,61,3):
     x=d[a,b,t];y=d[a,5-b,t]
     S=(x['im']+y['im'])/2;D=(x['im']-y['im'])/2
     good=abs(D)>abs(S)
     oriented+=good and D*math.sin(4*math.pi*a*b/5)>0
     opposed+=good;both+=x['correct'] and y['correct'];total+=1
  assert both<=oriented<=opposed<=total==72
  out.append(dict(rule=panel['rule'],blank=blank,pairs=total,opposed=opposed,oriented=oriented,both=both))
print(checks,checks_tiny,out)
Path('reflection.json').write_text(json.dumps(dict(edge_checks=checks,small_wave=checks_tiny,records=out),indent=1)+'\n')
