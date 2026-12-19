from leading import *
import math,random
def metric(raw,d):
 r=.04*.20890894205034952/d**2
 z=sorted(raw)
 gaps=[v-u for u,v in zip(z,z[1:])]
 i=gaps.index(max(gaps))
 if i not in (1,2) or z[4]<=z[0]:return 0.
 if i==1:z=[-x for x in reversed(z)]
 return (z[1]-z[0])/(r*r*(z[4]-z[0]))
def run():
 seed=random.Random(355)
 obs={};scores={};rows=Path('raw.txt').read_text().splitlines()
 for row in rows:
  L,D,tag,amp,*q=row.split();d=int(D);A=float(amp);y=list(map(float,q));assert len(y)==10 and all(map(math.isfinite,y))
  x=[y[:5],y[5:]]
  key=(int(L),d,tag,A);assert key not in obs
  r=.04*.20890894205034952/d**2
  obs[key]=x
  for noise in (0,1):
   if noise:
    for j in range(2):
     gain=seed.choice([-1,1])*seed.uniform(.13,3.)
     bias=seed.uniform(-1,1)*r**4*100
     x[j]=[gain*(t+seed.uniform(-.025,.025)*r**4)+bias for t in x[j]]
     seed.shuffle(x[j])
   v=min(metric(t,d) for t in x)
   s=scores.setdefault(f'{L}/{noise}',dict(count=0,target=math.inf,negative=0.,wrong=0))
   s['count']+=1
   if affine(tag):s['target']=min(v,s['target'])
   else:s['negative']=max(v,s['negative'])
   s['wrong']+=int((v>.15)!=affine(tag))
 for L,n in [(10,625),(65,12)]:
  for d in [1,8,32]:
   for A in (0.,.001,-.001,.1,-.1):assert sum(z[0]==L and z[1]==d and z[3]==A for z in obs)==n
 for k,v in scores.items():
  print(k,v)
  assert not v['wrong'] and v['target']>.17850 and v['negative']<.12966
 Path('scores.json').write_text(json.dumps(scores,indent=1))
if __name__=='__main__':run()
