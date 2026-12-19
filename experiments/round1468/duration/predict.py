from pathlib import Path
import json,statistics,hashlib
def values(r):
 c,d=r['common'],r['difference']
 a=[c+d/2,c-d/2,d]
 assert abs(max(map(abs,a))-max(r['end'],r['endpair']))<1e-10
 return a
def vector(data,n):
 g={(r['noise'],r['b']):values(r) for r in data['tests']}
 keys=[(m,b) for m in [0,n] for b in [.02,-.02]]
 return [v for k in keys for v in g[k]] if all(k in g for k in keys) else None
def train():
 src=Path('../../round1428/boundary/results')
 for h,d in [(1,.125),(1,.0625),(.5,.0625)]:
  a={};hashes={}
  for w in (448,512):
   for s in range(3101,3109):
    for p in src.glob(f'*/1.75_{h}_{d}_{w}_1_{s}.out'):
     assert (w,s) not in a
     a[w,s]=json.loads(p.read_text())
     hashes[p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
  if len(a)!=16:continue
  rows=[]
  for n in [1e-6,1e-5]:
   groups=[[vector(a[w,s],n) for s in range(3101,3109)] for w in [448,512]]
   if any(v is None for group in groups for v in group):continue
   lo,hi=[[statistics.mean(v) for v in zip(*group)] for group in groups]
   for power in (1,2,3):
    f=(478**power-448**power)/(512**power-448**power)
    pred=[x+f*(y-x) for x,y in zip(lo,hi)]
    rows.append(dict(noise=n,power=power,values=pred))
    print(h,d,n,power,max(map(abs,pred)))
  p=Path(f'pred-{h}-{d}.json')
  text=json.dumps(dict(h=h,dt=d,hashes=hashes,rows=rows),sort_keys=True,indent=2)
  if p.exists():assert p.read_text()==text
  else:p.write_text(text)
if __name__=='__main__':train()
