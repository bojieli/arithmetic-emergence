from pathlib import Path
import json,math
def norm(a):return math.sqrt(sum(x*x for x in a))
def coef(r,k):return sum(r[k]['coef'][2:],[])
def predict(r,k,s):
 a,b,c,d=coef(r,k)
 return [a-s*c,b-s*d,c+s*a,d+s*b]
def miss(x,y):return norm([a-b for a,b in zip(x,y)])/norm(y)
files=sorted(Path('results').glob('*/*/*.out'))
print(len(files),'of 24 batches')
for f in files:
 prev=Path('../../round1693/memory/results/1692')/f.parent.name/f.name
 if not prev.exists():print('waiting for',prev);continue
 for site in ('core','sensor'):
  single,q1,q3=[r for r in json.loads(f.read_text()) if r['site']==site]
  old,half,_=[r for r in json.loads(prev.read_text()) if r['site']==site]
  assert [q1['delay'],q3['delay']]==[1412.5,1977.5] and half['delay']==1695
  valid=all(r['valid'] for r in [single,half,q1,q3])
  for k in ['raw','odd']:
   assert miss(coef(single,k),coef(old,k))<1e-7
   errors=[miss(coef(y,k),predict(single,k,s)) for s,y in [(1,q1),(-1,q3)]]
   amps=[y[k]['amp']/(math.sqrt(2)*single[k]['amp']) for y in [q1,q3]]
   slope=miss([a+b for a,b in zip(q1[k]['slope'],q3[k]['slope'])],half[k]['slope'])
   print(f.stem,site,k,valid,valid and max(errors)<.25,errors,amps,slope)
