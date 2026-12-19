from pathlib import Path
import csv,base64,json,numpy as np
base=Path('../../round1526/scaling')
def rms(a):return float(np.sqrt(np.mean(a*a)))
def ratio(a,b):return a/b if b>0 else None
def load(f):
 x=json.loads(f.read_text())
 a=np.frombuffer(base64.b64decode(x['change'],validate=True),dtype='<f8')
 assert a.shape==(30001,) and abs(abs(a).max()-x['metrics']['lateMax'])<1e-9
 return a,x['reference']
def triple(row):
 h,d,seed=row['h'],row['dt'],row['seed']
 tag=f'1.25_{h}_{d}_3_32_{seed}'
 f,=(base/'results').glob(f'*/{tag}_0.003.out')
 B,ref=load(f)
 C,ref2=load(f.with_name(tag+'_0.0015.out'))
 old=json.loads((Path('../../round1466/reflection/results')/f.parent.name/(tag+'.out')).read_text())
 assert old['sha256']==ref==ref2
 A=np.fromfile(Path('../../round1524/shared/results/1466')/f.parent.name/(tag+'.out'),dtype='<f8')
 L=A-2*B
 K=8*(B-2*C)
 E=L-K
 t=np.linspace(-1,1,len(L))
 def split(v):
  m=v.mean()
  b=np.sum(v*t)/np.sum(t*t)
  w=v-m-b*t
  assert abs(rms(v)**2-m*m-rms(b*t)**2-rms(w)**2)<1e-15
  return float(m),float(b/7500),w
 def forecast(v):
  p=np.polyfit(t[:15001],v[:15001],1)
  return rms(v[15001:]-np.polyval(p,t[15001:]))
 def rate(v):return rms((v[2400:]-v[:-2400])/1200)
 l,s,x=split(L);e,z,y=split(E);k,u,w=split(K)
 assert max(abs(rms(v)-float(row[n])) for v,n in [(A,'strong'),(L,'linear'),(E,'cubic'),(K/8,'weak')])<1e-12
 return dict(h=h,dt=d,seed=seed,linear=rms(L),cubic=rms(E),linearMean=l,cubicMean=e,linearSlope=s,cubicSlope=z,residualFraction=ratio(rms(x)**2,rms(L)**2),detrendedLinear=rms(x),detrendedCubic=rms(y),detrendedRatio=ratio(rms(y),rms(x)),correlation=ratio(float(np.mean(x*w)),rms(x)*rms(w)),rateRatio=ratio(rate(E),rate(L)),forecastRatio=ratio(forecast(E),forecast(L)),peakLinear=float(abs(L).max()),peakCubic=float(abs(E).max()))
rows=[triple(r) for r in csv.DictReader(open(base/'scaling.csv'))]
assert len(set((r['h'],r['dt'],r['seed']) for r in rows))==len(rows)
print(len(rows),'of 24 triples')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for key in sorted({(r['h'],r['dt']) for r in rows}):
  group=[r for r in rows if (r['h'],r['dt'])==key]
  print(key,len(group),'improved detrended, rates, holdout',*[sum(r[k] is not None and r[k]<1 for r in group) for k in ['detrendedRatio','rateRatio','forecastRatio']])
  for r in group:
   print(*(r[k] for k in ['seed','residualFraction','detrendedRatio','correlation','rateRatio','forecastRatio']))
