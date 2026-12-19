from analysis import *
from origin import estimate
import math,cmath
from itertools import product
from origincases import geometry
def errbounds():
 h=.19671567867310397
 a0,b0=[2+h*h*(.2*log(x)-.8) for x in (84.7944954564049,35.20767855410689)]
 delta=(a0-b0)/2;z=exp(-.08)
 poles=[]
 for k in [1,-1]:
  for sign in [1,-1]:
   p=sign*cmath.sqrt(2+delta**2+k*sqrt(4+4*delta**2+2*(math.cosh(.08)-1)))
   a,b=p+delta,p-delta
   l=((a0+b0)/2-p)/(h*h)
   r=(a*b*b-a-b)/(2*z*(a+b)*(a*b-2))
   poles.append((abs(l-7.5),abs(r)))
 mu=poles[0][0]-7.5
 tail=z**690*(691/(1-z)+z/(1-z)**2)
 def alias(j):return sum(r*(7.5/d)**j/(d-7.5) for d,r in poles[1:])
 def bounds(x):
  j=math.ceil(x/5)
  low=exp(-4)*((math.e*exp(-4)*7.5/j)**j)
  high=exp(-exp(9.2)*mu)/mu
  quadrature=2*sqrt(2)/mu/(exp(math.pi**2/(4*.05)*2)-1)
  spatial=4/mu*1e-40
  return alias(j)+tail+poles[0][1]*(low+high+quadrature+spatial)
 return dict(mu=mu,poles=poles,tail=tail,errors={str(x):bounds(x) for x in (65,115,185,235,305,425,475)})
def discrepancy(A,B):
 assert A.keys()==B.keys()
 return max(abs(x/y-1) for k in A for m,row in A[k].items() for x,y in zip(row,B[k][m]))
y=read('fine.txt');v=read('check.txt');f=read('origin.txt');g=read('origincheck.txt')
e=errbounds()
def limits(H,R):
 return [max(e['errors'][str(x)]/row[i] for u in H.values() for row in u.values()) for i,x in enumerate(R)]
out=dict(transform=e,near=limits(v,[115,235,475]),rays=limits(g,[65,185,305,425]),three=discrepancy(y,v),four=discrepancy(f,g))
print(out)
D={int(n)//4:list(map(float,r)) for n,*r in (l.split() for l in Path('cloudrecord.txt').read_text().splitlines())}
cloudcheck=[]
for k,d in enumerate([2,3,4]):
 src=[]
 for b in product([0,1],repeat=d-1):
  idx=sum(j*6**p for p,j in enumerate(b));m=math.prod([.6 if j==0 else .4 for j in b])
  for w,x,j in [(.15,35,1),(.35,37,7),(.50,42,4)]:src.append([w*m,x,idx,j])
 a=weight(g['t'+str(d)],src)
 b=[]
 for i in range(4):
  vals=[]
  for t in range(1,701):
   y=fsum(w*D[t-j][9*i+3*h+k] for h,(w,j) in enumerate([(.15,1),(.35,7),(.50,4)]) if t>j)
   vals.append(y*exp(-.08*(t-1)))
  b.append(fsum(vals))
 r=dict(dim=d,ana=a,meas=b,err=[v/u-1 for v,u in zip(b,a)],estimated=estimate(b))
 print(r);cloudcheck.append(r)
out['cloud']=cloudcheck
clouds=json.loads(Path('clouds.json').read_text())
guarantee={}
for tag in ['h','p']:
 ls=[]
 for err in [0.0001,.001,.01]:
  safe=0;bad=0
  for r in geometry():
   if r['name'][0]!=tag:continue
   for q in clouds[r['name']]:
    y=weight(g[r['name']],q['atoms'])
    v=[estimate([v*(1+sign*err*(-1)**j) for j,v in enumerate(y)]) for sign in [-1,1]]
    ok=all(u is not None and round(u[0])==r['dim'] for u in v)
    safe+=ok;bad+=any(u is None for u in v)
  ls.append([err,safe,bad])
 guarantee[tag]=ls
print(guarantee)
out['guarantee']=guarantee
Path('validation.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
