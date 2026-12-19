from pathlib import Path
import json,math
def norm(v):return math.sqrt(sum(x*x for x in v))
def rotation(v):
 a,b,c,d=v
 return [-c,-d,a,b]
def estimate(h,b,t):
 return [.5*x*(1-math.cos(t))+y*math.sin(t) for x,y in zip(h,b)]
def error(z,p,h):
 return norm([x-y for x,y in zip(z,p)])/norm(h)
for f in sorted(Path('results').glob('*/*/*.out')):
 refs=[Path('../../round'+s)/f.parent.name/f.name for s in ['1693/memory/results/1692','1711/phase/results/1710']]
 if not all(r.exists() for r in refs):print('pending',f);continue
 for site in ['core','sensor']:
  def load(p):return [r for r in json.loads(p.read_text()) if r['site']==site]
  _,half,_=load(refs[0]);_,q1,q3=load(refs[1]);_,p1,p2=load(f)
  assert [r['delay'] for r in [half,q1,q3,p1,p2]]==[1695,1412.5,1977.5,1553.75,2118.75]
  valid=all(r['valid'] for r in [half,q1,q3,p1,p2])
  for k in ['raw','odd']:
   for p in [p1,p2]:
    t=2*math.pi*p['delay']/1130
    errors=[]
    for slopes in (False,True):
     h,u,v,z=[r[k]['slope'] if slopes else sum(r[k]['coef'][2:],[]) for r in [half,q1,q3,p]]
     b=[(x-y)/2 for x,y in zip(u,v)]
     errors.append(error(z,estimate(h,b,t),h))
     if not slopes:baseline=error(z,estimate(h,[x/2 for x in rotation(h)],t),h)
    print(f.stem,site,k,p['delay'],valid and max(errors)<.15,*errors,baseline)
