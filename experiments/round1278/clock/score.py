from pathlib import Path
import math,csv
def load(f,T):
 with open(f) as stream:
  a=[{k:float(v) for k,v in row.items()} for row in csv.DictReader(stream)]
 assert len(a)==T*2+1 and all(r['t']==i*.5 and all(map(math.isfinite,r.values())) for i,r in enumerate(a))
 return a
def variation(a,key):
 return max(abs(r[key]/a[0][key]-1) for r in a)
for h in [1,.5]:
 for q in [4,8]:
  def get(T,A,F):
   return load(f'{h}_{q}_{T}_{A}_{F}.csv',T)
  weak=[variation(get(100,A,1),'charge') for A in [.02,.01,.005]]
  print(h,q,'weak',*weak,'slopes',*[math.log2(x/y) for x,y in zip(weak,weak[1:])])
  for F in [0,1]:
   a=get(768,.08,F)
   ref=Path('../../round1242/binding')/(('' if F else 'free')+f'gauss_{h}_{q}_768.csv')
   delta=None
   if ref.exists():
    b=load(ref,768)
    delta=max(abs(x[k]-y[k]) for x,y in zip(a,b) for k in y)
   print(h,q,'full',F,'min retention',min(x['inner']/a[0]['non'] for x in a),'global',variation(a,'charge'),'inner',variation(a,'charge24'),'energy',variation(a,'total'),'max archive delta',delta)
