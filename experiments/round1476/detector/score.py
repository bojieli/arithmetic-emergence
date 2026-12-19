from pathlib import Path
import csv,json,numpy as np,statistics,gzip,base64
source=Path('../../round1434/spatial')
gains=json.loads((source/'gains.json').read_text())
locations=['site','observer']
def decode(f,n):
 v=np.fromfile(f,dtype='<f8').reshape(n,-1,2)
 j=28201 if n==2 else 56401
 assert v.shape[1]==2*j-(8 if n==2 else 16)
 return {loc:y*np.array(gains[loc][:2]) for loc,y in zip(locations,[v[:,:j],v[:,j:]])}
training=[]
for run,ref in [(1392,1424),(1343,1432)]:
 f,=Path(f'results/{run}').glob('*/*.out')
 a=decode(f,2)
 file,=Path(f'../../round{ref}').glob('*/tables.json')
 for loc in locations:
  n,buf=json.loads(file.read_text())[loc]
  original=np.frombuffer(gzip.decompress(base64.b64decode(buf)),dtype='<f8').reshape(-1,2)[:n:2]
  assert abs(original-a[loc][1]).max()<1e-9
 training.append(a)
def measure(y,loc,h,e,p):
 if not np.isfinite(y).all():return None
 w=(e**p-.003**p)/(.006**p-.003**p) if p else 1
 c,b=[a[loc][0]+w*(a[loc][1]-a[loc][0]) if w!=1 else a[loc][1] for a in training]
 knots=b+(h*h-.25)*(c-b)/.75
 if np.diff(knots,axis=0).min()<=0:return None
 mid=knots.mean(1)
 z=np.empty_like(y)
 for j in range(2):
  q=knots[:,j];v=y[:,j]
  i=np.clip(np.searchsorted(q,v)-1,0,len(q)-2)
  z[:,j]=mid[i]+(v-q[i])*(mid[i+1]-mid[i])/(q[i+1]-q[i])
 if np.diff(z,axis=0).min()<=0:return None
 r=(z[2400:]-z[:-2400])/1200-1
 return dict(Gap=float(abs(z[:,0]-z[:,1]).max()),Individual=float(abs(r).max()),Pair=float(abs(r[:,0]-r[:,1]).max()))
rows=[];checks=[]
for f in sorted(Path('results/1434').glob('*/*.out')):
 a=decode(f,3)
 old=json.loads((source/'results'/f.parent.name/f.name).read_text())['rows']
 for i in range(3):
  x=old[14+2*i]
  h,e=x['h'],x['eps']
  assert x['stop']==29400 and e==[.003,.006,.01][i] and x['noise']==1e-6
  for p in range(3):
   good=bool(x['identified'] and x['readout'] and x['retention']>=.5 and x['charge']<.001 and x['energy']<=1e-5 and x['core'])
   row=dict(seed=x['seed'],h=h,eps=e,power=p,other=good)
   for loc in locations:
    m=measure(a[loc][i],loc,h,e,p)
    if p==0 or e==.006:
     assert (m is not None)==(loc=='site' or x['readable'])
     if m:checks.extend(abs(v-x['pred'+loc+k]) for k,v in m.items())
    for k in ['Gap','Individual','Pair']:row[loc+k]=m[k] if m else None
   valid=all(row[loc+'Gap'] is not None for loc in locations)
   gap=max(row[loc+'Gap'] for loc in locations) if valid else None
   rate=max(row[loc+k] for loc in locations for k in ['Individual','Pair']) if valid else None
   row.update(gap=gap,rate=rate,passed=good and valid and gap<=.05 and rate<=.0005)
   rows.append(row)
print(len(rows)//9,'of 24 batches',len(checks),'checks',max(checks,default=0))
assert max(checks,default=0)<1e-8
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for key in sorted({(r['h'],r['eps']) for r in rows}):
  g={(r['seed'],r['power']):r for r in rows if (r['h'],r['eps'])==key}
  seeds={s for s,p in g}
  def median(k,p):
   a=[g[s,p][k] for s in seeds if g[s,p][k] is not None]
   return statistics.median(a) if a else None
  wins=sum(g[s,2]['observerGap']<g[s,0]['observerGap'] for s in seeds if all(g[s,p]['observerGap'] is not None for p in (0,2)))
  print(*key,len(seeds),wins,*[(p,sum(g[s,p]['passed'] for s in seeds),median('observerGap',p),median('gap',p)) for p in range(3)])
