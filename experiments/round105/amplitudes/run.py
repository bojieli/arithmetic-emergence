from pathlib import Path
import json,sys,statistics
src=Path('../../round103/periodic')
sys.path.insert(0,str(src.resolve()))
from analyze import periodic
def rates(v,a):
 q=[(x[16]-x[20])/a[0][16] for x in a]
 first=next((round(j*1.6,2) for j in range(len(q)-31) if min(q[j:j+32])>.05),None)
 b=[x[25]/a[0][24] for x in a[678:905]]
 v.update(first=first,mid_peak=max(b),mid_mean=statistics.mean(b),last_harmonic=q[-1],last_action=a[-1][25]/a[0][24])
 return v
base=json.loads((src/'results.json').read_text())['5']
ref=[list(map(float,l.split())) for l in (src/'packet5.txt').read_text().splitlines() if l.split()[0].isdigit()]
series=[rates(base,ref)]
for i in range(4):
 if not Path(f'packet{i}.txt').exists():continue
 series.append(rates(*periodic(i)))
series.sort(key=lambda v:v['amp'])
order={}
for k,sign,e in [('first',-1,51.2),('last_harmonic',1,.01),('last_action',-1,.01)]:
 x=[v[k] if v[k]!=None else 2894.4 for v in series]
 d=[round(sign*(b-a),12) for a,b in zip(x,x[1:])]
 order[k]=dict(delta=d,ordered=min(d,default=0)>=0,close=[abs(a)<=e for a in d])
for v in series:print(v['amp'],v['first'],v['last_harmonic'],v['last_action'],v['series'][-1]['share2'],v['gate'])
print(order)
Path('results.json').write_text(json.dumps(dict(series=series,order=order),indent=2)+'\n')
