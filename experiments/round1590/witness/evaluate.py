from pathlib import Path
from fractions import Fraction as F
import csv,json
def certificate(active):
 assert 2<=len(active)<=3
 cols=[]
 for r in active:
  f,g=F(r['f']),F(r['g'])
  col=[(f,0,-1),(0,g,-1),(f,-g,0)][r['component']]
  cols.append(tuple(F(x)*r['sign'] for x in col))
 a,b,c=zip(*cols)
 if len(a)==2:
  v=a if any(a) else b
  w=[v[1],-v[0]]
 else:
  w=[a[i-2]*b[i-1]-b[i-2]*a[i-1] for i in range(3)]
 norm=sum(w)
 w=[x/norm for x in w]
 assert min(w)>=0 and sum(w)==1
 def blend(v):return sum(x*y for x,y in zip(w,v))
 assert blend(a)==blend(b)==0
 return blend(c),w
seen=set();rows=[];details=[]
for p in sorted(Path('results/1560').glob('*/*.out')):
 ref=Path('../../round1587/minimax')/p
 if not ref.exists():continue
 assert p.name not in seen
 seen.add(p.name)
 for r,old in zip(json.loads(p.read_text()),json.loads(ref.read_text()),strict=True):
  keys=['seed','h','dt','target','loc','interval']
  assert all(r[k]==old[k] for k in keys)
  bound,w=certificate(r['active'])
  assert abs(float(bound)-old['upper'])<1e-8 and abs(float(bound)-r['upper'])<1e-8
  info={k:r[k] for k in keys}
  kinds={a['component'] for a in r['active']}
  rows.append(dict(info,count=len(w),ppm=float(bound*1000000),impossible=bound>F(1,2000),mixed=2 in kinds and len(kinds)>1,individual=1e6*r['individual'],slack=old['upper']-float(bound),fraction=str(bound)))
  for a,v in zip(r['active'],w):
   details.append(dict(info,**a,weight=float(v),fraction=str(v)))
print(len(seen),'of 24 batches')
for name,group in [('summary',rows),('windows',details)]:
 if group:
  with open(name+'.csv','w') as f:
   writer=csv.DictWriter(f,group[0]);writer.writeheader();writer.writerows(group)
for r in rows:
 if r['impossible']:print(*(r[k] for k in ['seed','h','dt','target','loc','interval','ppm','mixed']))
