from pathlib import Path
import base64,csv,json,statistics
import numpy as np
def predict(a):
 odd=a[:,1]-a[:,0]
 even=2*(a[:,1]+a[:,0])
 return np.stack([even+odd,even-odd],axis=1)
def interp(x,idx):
 assert min(idx)>=0 and max(idx)<=len(x)-1+1e-8
 i=np.minimum(idx.astype(int),len(x)-2)
 return x[i]+(x[i+1]-x[i])*(idx-i)[:,None,None]
def peak(y):return float(np.max(abs(y)))
def residual(y):
 t=np.arange(len(y),dtype=float)
 t-=t.mean()
 return y-y.mean(axis=0)-t[:,None]*((t@y)/(t@t))
def compare(ref,target,s):
 factor=(s/1.25)**2
 n=min(60001,int(np.floor(60000*factor+1e-8))+1)
 idx=np.arange(n)/factor
 base=predict(ref)
 actual=target[:n,2:]
 models=dict(scaled=interp(base,idx),fixed=base[:n],local=predict(target[:n]),line=idx[:,None,None]*base[9600]/9600)
 for name,y in models.items():
  err=y-actual
  row=dict(model=name,end=(n-1)/2)
  for k,fn in [('common',lambda x:x.mean(axis=2)),('difference',lambda x:x[:,:,0]-x[:,:,1]),('ordinary',lambda x:x[:,:,0]),('central',lambda x:x[:,:,1])]:
   row[k+'Abs']=peak(fn(err))
   row[k]=row[k+'Abs']/peak(fn(actual))
  row['detrended']=peak(residual(err.mean(axis=2)))
  yield row
def main():
 data={};checks=[]
 for f in sorted(Path('results').glob('*/*/*.out')):
  r=json.loads(f.read_text())
  k=r['h'],r['d'],r['s']
  assert k not in data
  data[k]=np.frombuffer(base64.b64decode(r['data'],validate=True),dtype='<f8').reshape(60001,4,2)
  checks.append(r['error'])
 print(len(data),'of 24 batches',4*len(checks),'checks',max(checks,default=0))
 rows=[]
 for (h,d,s),a in sorted(data.items()):
  ref=data.get((h,d,1.25))
  if ref is None:continue
  g=list(compare(ref,a,s))
  if s==1.25:assert abs(g[0]['common']-g[2]['common'])<1e-12
  rows.extend(dict(h=h,dt=d,s=s,**x) for x in g)
  print(h,d,s,*['%.5g'%r['common'] for r in g],'diff',round(g[0]['difference'],5),'detrended',g[0]['detrended'],g[3]['detrended'])
 if rows:
  with open('summary.csv','w') as f:
   w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
  for h,d in sorted({(r['h'],r['dt']) for r in rows}):
   def select(m):return [x for x in rows if x['model']==m and (x['h'],x['dt'])==(h,d) and x['s']!=1.25]
   a,b,c=[select(m) for m in ('scaled','fixed','line')]
   if a:print('totals',h,d,len(a),sum(r['common']<.1 for r in a),sum(r['common']<r['difference'] for r in a),sum(r['detrended']<q['detrended'] for r,q in zip(a,c,strict=True)),*[statistics.median(x['common'] for x in g) for g in (a,b,c)])
if __name__=='__main__':main()
