from pathlib import Path
import csv,json,statistics,collections
files=sorted(Path('results').glob('*/*/*.out'))
print(len(files),'of 51 batches')
out=[];groups=collections.defaultdict(list)
for f in files:
 a=json.loads(f.read_text());assert len(a)==20
 source=f.parents[1].name
 for noise in [1e-6,1e-5]:
  for sign in [1,-1]:
   x=dict(source=source,beta=int(f.stem.split('_')[4])/100 if source=='1373' else 1,sign=sign,noise=noise,**{k:a[0][k] for k in ['seed','eps','h','dt']})
   for method in ['paired','independent']:
    g={r['pulse']:r for r in a if r['noise']==noise and r['method']==method}
    assert len(g)==5
    keys=[0,.002,-.002,sign*.02]
    ok=all(g[t]['readout'] for t in keys)
    x[method]=x[method+'_linear']=None
    if ok:
     z,p,m,y=[[g[t][k] for k in ['age0','age1']] for t in keys]
     err=[[],[]]
     for b,u,v,w in zip(z,p,m,y):
      linear=sign*5*(u-v)
      err[0].append(abs(linear-(w-b)))
      err[1].append(abs(linear+50*((u-b)+(v-b))-(w-b)))
     x[method+'_linear']=max(err[0]);x[method]=max(err[1])
   groups[source,x['eps'],noise].append(x);out.append(x)
if out:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,out[0]);w.writeheader();w.writerows(out)
 for k,g in sorted(groups.items()):
  common=[x for x in g if x['paired']!=None and x['independent']!=None]
  print(k,len(g),'common',len(common))
  for method in ['paired','independent']:
   print(method,'readable, below .01, shared medians quadratic and linear',sum(x[method]!=None for x in g),sum(x[method]!=None and x[method]<.01 for x in g),*[statistics.median(x[t] for x in common) if common else None for t in [method,method+'_linear']])
