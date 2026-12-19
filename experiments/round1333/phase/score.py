from pathlib import Path
from jobs import schedule
import numpy as np,csv,json,zlib,base64
expected={'_'.join(map(str,j))+'.out':j for rank,j in schedule()}
assert len(expected)==24
seen=set();digests=set();groups={};rows=[]
for f in sorted(Path('results').glob('*/*.out')):
 _,h,dt,idx,_,_=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 assert data['sha256'] not in digests and len(data['rows'])==5
 digests.add(data['sha256'])
 tr=np.frombuffer(zlib.decompress(base64.b64decode(data['trace'])),dtype='<f8').reshape(9601,5)
 assert np.isfinite(tr).all() and tr.min()>0
 case=idx//4+3
 g=groups.setdefault((case,h,dt),{})
 for k,x in enumerate(data['rows']):
  j=idx%4*5+k
  q=tr[:,k]/tr[0,k]-1
  assert abs(x['charge']-abs(q).max())<1e-12
  if j==0 and h==1 and dt==.125:
   ref=np.fromfile(f'../../round1332/parity/case{case}.bin',dtype='<f8').reshape(-1,17)
   delta=abs(q-(ref[:,8]/ref[0,8]-1)).max()
   print('control',case,delta)
   assert delta<1e-7
  g[j]=q
  x.update(case=case,h=h,dt=dt,j=j,success=x['charge']<.001 and x['retention']>=.5 and x['readable'] and max(x['individual'],x['pair'])<=500 and x['energy']<=1e-5)
  rows.append(x)
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for key,g in sorted(groups.items()):
 print(key,len(g),'phases, passes',sum(r['success'] for r in rows if (r['case'],r['h'],r['dt'])==key))
 if len(g)!=20:continue
 a=np.stack([g[j] for j in range(20)])
 amp=abs(np.fft.rfft(a,axis=0)/20).max(axis=1)
 mismatch=abs(a[:10]-a[10:]).max()
 print('mean, fifth, tenth, paired, subsampling, flag',amp[0],2*amp[1],2*amp[2],mismatch,abs(a.mean(axis=0)-a[::2].mean(axis=0)).max(),key[0]==4 and mismatch>1e-7)
