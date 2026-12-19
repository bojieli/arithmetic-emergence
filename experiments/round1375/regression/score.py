from pathlib import Path
import csv,json,statistics,collections
files=sorted(Path('results').glob('*/*/*.out'))
print(len(files),'of 51 batches')
out=[];groups=collections.defaultdict(list);checks=[]
for f in files:
 a=json.loads(f.read_text());assert len(a)==10
 source=f.parents[1].name
 ref=Path('../../round1374/noise')/f
 if ref.exists():
  prev=[x for x in json.loads(ref.read_text()) if x['method']=='independent']
  for r,s in zip(a,prev,strict=True):
   assert r['readout']==s['readout']
   if r['readout']:checks.extend(abs(x-s['age'+str(j)]) for j,x in enumerate(r['endpoint']))
 for noise in [1e-6,1e-5]:
  g={r['pulse']:r for r in a if r['noise']==noise}
  for sign in [1,-1]:
   x=dict(source=source,beta=int(f.stem.split('_')[4])/100 if source=='1373' else 1,sign=sign,noise=noise,**{k:a[0][k] for k in ['seed','eps','h','dt']})
   keys=[0,.002,-.002,sign*.02]
   for method in ['endpoint','fit','smooth']:
    x[method]=None
    if not all(g[t]['readout'] for t in keys):continue
    errors=[]
    for j in [0,1]:
     b,p,m=[g[t][method][j] for t in keys[:3]]
     pred=sign*5*(p-m)+50*((p-b)+(m-b))
     target=g[sign*.02]['clean'][j]-g[0]['clean'][j]
     errors.append(abs(pred-target))
    x[method]=max(errors)
   groups[source,x['eps'],noise].append(x);out.append(x)
print('matched ages',len(checks),max(checks,default=None))
assert max(checks,default=0)<1e-7
if out:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,out[0]);w.writeheader();w.writerows(out)
 for k,g in sorted(groups.items()):
  print(k,len(g),'readable',sum(x['fit']!=None for x in g))
  for method in ['endpoint','fit','smooth']:
   v=[x[method] for x in g if x[method]!=None]
   print(method,'below .01, median, max',sum(t<.01 for t in v),statistics.median(v) if v else None,max(v,default=None))
