from pathlib import Path
import json,math
def norm(v):return math.sqrt(sum(x*x for x in v))
def diff(x,y):return [a-b for a,b in zip(x,y)]
def add(x,y):return [a+b for a,b in zip(x,y)]
def rotation(x):
 a,b,c,d=x
 return [-c,-d,a,b]
for f in sorted(Path('../../round1711/phase/results/1710').glob('*/*.out')):
 ref=Path('../../round1693/memory/results/1692')/f.parent.name/f.name
 if not ref.exists():continue
 for site in ['core','sensor']:
  _,half,full=[r for r in json.loads(ref.read_text()) if r['site']==site]
  _,q1,q3=[r for r in json.loads(f.read_text()) if r['site']==site]
  assert [r['delay'] for r in [half,full,q1,q3]]==[1695,2260,1412.5,1977.5]
  for k in ['raw','odd']:
   a,b,c,d=[sum(r[k]['coef'][2:],[]) for r in [half,full,q1,q3]]
   x,y,z=[r[k]['slope'] for r in [half,q1,q3]]
   passed=all(r['valid'] for r in [half,full,q1,q3])
   print(f.stem,site,k,passed,*[round(v,5) for v in [norm(diff(add(c,d),a))/norm(a),norm(diff(diff(c,d),rotation(a)))/norm(a),norm(b)/norm(a),norm(diff(add(y,z),x))/norm(x)]])
