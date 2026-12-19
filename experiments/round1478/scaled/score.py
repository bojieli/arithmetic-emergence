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
 f,=Path(f'../../round1476/detector/results/{run}').glob('*/*.out')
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
root=Path('../../round1476/detector')
base={(float(r['h']),int(r['seed']),float(r['eps']),int(r['power'])):r for r in csv.DictReader((root/'summary.csv').open())}
rows=[];checks=[]
for f in sorted(Path('../../round1477/blind/results/1434').glob('*/*.out')):
 ref=Path('results/1434')/f.parent.name/f.name
 if not (root/ref).exists():continue
 a=decode(root/ref,3)
 old=json.loads((source/'results'/f.parent.name/f.name).read_text())['rows']
 for i,r in enumerate(json.loads(f.read_text())):
  h,e,s,u=r['h'],r['eps'],r['seed'],r['estimate']
  assert e==[.003,.006,.01][i]
  if (h,s,e,2) not in base:continue
  record=old[14+2*i]
  assert (record['h'],record['seed'],record['eps'],record['noise'])==(h,s,e,1e-6)
  B=record['B']
  r['unscaled']=u
  r['inferredB']=B
  if u is not None and B is not None and B>0:
   rms=u*.0512*np.exp(-.125)
   u=float(u*np.exp(.125*(.95/B-1)))
   assert abs(u-rms/(.0512*np.exp(-100/(2*(20*np.sqrt(B/.95))**2))))<1e-14
  else:u=None
  r['estimate']=u
  row=dict(r,relative=abs(u/e-1) if u is not None else None)
  for label,v,p in [('fixed',e,0),('given',e,2),('blind',u,2)]:
   locs=[measure(a[loc][i],loc,h,v,p) if v is not None else None for loc in locations]
   valid=all(locs)
   gap=max(m['Gap'] for m in locs) if valid else None
   rate=max(max(m['Individual'],m['Pair']) for m in locs) if valid else None
   passed=valid and base[h,s,e,2]['other']=='True' and gap<=.05 and rate<=.0005
   if label!='blind':
    b=base[h,s,e,p]
    assert str(passed)==b['passed']
    if valid:checks.extend([abs(gap-float(b['gap'])),abs(rate-float(b['rate']))])
   row[label+'Gap']=gap
   row[label+'Rate']=rate
   row[label+'Observer']=locs[1]['Gap'] if locs[1] else None
   row[label+'Pass']=passed
  rows.append(row)
print(len(rows)//3,'of 24 batches',len(checks),'checks',max(checks,default=0))
assert max(checks,default=0)<1e-9
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for k in sorted({(r['h'],r['eps']) for r in rows}):
  g=[r for r in rows if (r['h'],r['eps'])==k]
  def med(key):
   vals=[r[key] for r in g if r[key] is not None]
   return statistics.median(vals) if vals else None
  print(*k,len(g),med('relative'),*[(t,sum(r[t+'Pass'] for r in g),med(t+'Observer'),med(t+'Gap')) for t in ('fixed','given','blind')])
