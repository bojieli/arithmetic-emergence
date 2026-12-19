from pathlib import Path
import json,sys
src=Path('../../round103/periodic')
sys.path.insert(0,str(src.resolve()))
from analyze import periodic,compare
def data(f):
 return [list(map(float,l.split())) for l in f.read_text().splitlines() if l.split()[0].isdigit()]
def first(a):return next((round(x[1]*.2,2) for x in a if (x[16]-x[20])>.05*a[0][16]),None)
base=json.loads((src/'results.json').read_text())['5']
ref=data(src/'packet5.txt')
out=dict(baseline=base,initial_cross=first(ref),tests={})
for i in range(3):
 if not Path(f'packet{i}.txt').exists():continue
 v,a=periodic(i)
 v.update(early=compare(a,ref,113),first=first(a))
 delta={k:v['series'][-1][k]-base['series'][-1][k] for k in ('core','second')}
 delta['velocity']=v['quarters'][-1]['velocity']-base['quarters'][-1]['velocity']
 v.update(delta=delta,sensitive=any(abs(d)>(.01 if k=='velocity' else .05) for k,d in delta.items()),passed=v['gate'] and max(v['early'].values())<.01)
 out['tests'][i]=v
 print(i,v['volume'],v['early'],v['passed'],v['first'],delta,v['series'][-1]['share2'],v['late'])
Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
