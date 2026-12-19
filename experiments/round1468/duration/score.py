from predict import train,vector,Path,json,statistics
import csv
train()
root=Path('../../round1443/quartic')
paired=root/'paired.csv'
rows=[]
if paired.exists():
 index={(float(r['h']),float(r['dt']),int(r['seed']),float(r['noise'])):r for r in csv.DictReader(paired.open())}
 for f in sorted(Path('.').glob('pred-*.json')):
  x=json.loads(f.read_text())
  h,d=x['h'],x['dt']
  for seed in range(3301,3309):
   for n in [1e-6,1e-5]:
    k=(h,d,seed,n)
    if k not in index:continue
    r=index[k]
    p,=(root/'results').glob(f'*/1.75_{h}_{d}_478_1_{seed}.out')
    y=vector(json.loads(p.read_text()),n)
    assert (y is not None)==(r['covered']=='True')
    if y is not None:assert abs(float(r['peak'])-max(map(abs,y)))<1e-10
    a=dict(h=h,dt=d,noise=n,seed=seed,actual=r['peak'],joint=r['passed'])
    for power,label in enumerate(['linear','square','cube'],1):
     z=next((v['values'] for v in x['rows'] if v['noise']==n and v['power']==power),None)
     pairs=list(zip(z,y,strict=True)) if z and y else []
     a[label]=max(abs(u-v) for u,v in pairs) if pairs else None
     a[label+'OK']=bool(pairs) and all((abs(u)<=.05)==(abs(v)<=.05) for u,v in pairs)
    for label in ('small','medium','quartic'):
     a[label]=float(r[label]) if r[label] else None
     a[label+'OK']=r[label+'OK']=='True'
    rows.append(a)
print(len(rows)//2,'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for key in sorted({(r['h'],r['dt'],r['noise']) for r in rows}):
  g=[r for r in rows if (r['h'],r['dt'],r['noise'])==key]
  print(*key,len(g),'joint',sum(r['joint']=='True' for r in g))
  for name in ['linear','square','cube','small','medium','quartic']:
   e=[r[name] for r in g if r[name] is not None]
   print(name,len(e),sum(r[name+'OK'] for r in g),statistics.median(e) if e else None)
