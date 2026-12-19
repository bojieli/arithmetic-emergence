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
def signed(y,loc,h):
 e,p=0,0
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
 return z[:,0]-z[:,1],dict(Gap=float(abs(z[:,0]-z[:,1]).max()),Individual=float(abs(r).max()),Pair=float(abs(r[:,0]-r[:,1]).max()))
def bound(series):
 codes=sorted(series)
 y=np.stack([series[j] for j in codes])
 peaks=np.max(abs(y),axis=1)
 delta=np.ptp(y,axis=0)
 k=int(np.argmax(delta))
 center=(y.max(axis=0)+y.min(axis=0))/2
 assert abs(abs(y-center).max()-.5*delta[k])<1e-12
 assert np.ptp(peaks)<=delta[k]+1e-12
 return dict(spread=float(np.ptp(peaks)),diameter=float(delta[k]),limit=float(delta[k]/2),elapsed=.5*k,low=codes[int(y[:,k].argmin())],high=codes[int(y[:,k].argmax())])
def save(name,rows):
 if rows:
  with open(name+'.csv','w') as f:
   w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
def main():
 batches={};checks=[];singles=[];rows=[]
 for run,folder,base in [(1479,'aperture',Path('../../round1480/profile')),(1497,'exterior',Path('.'))]:
  root=Path(f'../../round{run}/{folder}/results')
  for f in sorted((base/'results'/str(run)).glob('*/*.out')):
   data=json.loads((root/f.parent.name/f.name).read_text())
   code,seed=map(int,f.stem.split('_')[-2:])
   g=batches.setdefault((run,seed),{})
   assert code not in g
   launch=np.array(data['launch'])
   assert launch.shape==(5,375 if run==1497 else 125)
   curves={}
   g[code]=launch,curves
   for loc,ages in decode(f,3).items():
    for i,y in enumerate(ages):
     x=data['rows'][14+2*i]
     assert x['seed']==seed and x['noise']==1e-6 and x['stop']==29400 and x['eps']==[.003,.006,.01][i]
     result=signed(y,loc,x['h'])
     assert (result is not None)==(loc=='site' or x['readable'])
     if result is None:continue
     z,metrics=result
     checks.extend(abs(v-x['pred'+loc+k]) for k,v in metrics.items())
     curves[loc,x['eps']]=z
     k=int(abs(z).argmax())
     singles.append(dict(run=run,seed=seed,code=code,loc=loc,eps=x['eps'],peak=z[k],elapsed=.5*k,end=z[-1]))
 for (run,seed),g in sorted(batches.items()):
  if len(g)<2:continue
  mismatch=float(np.ptp(np.stack([v[0] for v in g.values()]),axis=0).max())
  assert mismatch<1e-12
  if run==1497:assert mismatch==0
  for loc in locations:
   for eps in [.003,.006,.01]:
    a={j:v[1][loc,eps] for j,v in g.items() if (loc,eps) in v[1]}
    out=bound(a) if len(a)==len(g) else dict.fromkeys(['spread','diameter','limit','elapsed','low','high'])
    rows.append(dict(run=run,seed=seed,profiles='-'.join(map(str,sorted(g))),n=len(g),loc=loc,eps=eps,mismatch=mismatch,readable=len(a),**out))
 assert max(checks,default=0)<1e-8
 print(sum(map(len,batches.values())),'of 48 batches',len(checks),'checks',max(checks,default=0))
 save('individual',singles);save('summary',rows)
 for key in sorted(set((r['run'],r['n'],r['loc'],r['eps']) for r in rows)):
  g=[r for r in rows if (r['run'],r['n'],r['loc'],r['eps'])==key]
  values=[r['limit'] for r in g if r['limit'] is not None]
  print(*key,len(g),len(values),sum(v>.001 for v in values),statistics.median(values) if values else None)
if __name__=='__main__':main()
