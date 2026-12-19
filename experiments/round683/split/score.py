import numpy as np
from pathlib import Path
ref=np.loadtxt('../../round654/formation/gaussian_1e-05_.05.txt')
ref=ref[ref[:,0]<=41000]
group={}
for tag in ['exact','local','sponge','dt','big','fixed']:
 path=Path(tag+'.txt')
 if not path.exists():continue
 rows=path.read_text().splitlines()
 good=np.array([np.fromstring(r,sep=' ') for r in rows[1:] if len(r.split())==11])
 good=good[good[:,1]==120]
 a=good[good[:,0]%10==0]
 b=a[a[:,0]%500==0]
 assert np.array_equal(b[:,0],ref[:len(b),0]) and np.isfinite(a).all()
 print('run',tag,'end',a[-1,0],'max E50/100/150 diff from R654',np.max(abs(b[:,6:9]-4*np.pi*ref[:len(b),5:8]),axis=0))
 print('samples t500,1000,1500  E100',np.round(b[1:4,7],7))
 for u,v in [(0,5000),(5000,10000),(10000,20000),(20000,30000),(30000,40000)]:
  if a[-1,0]<v:continue
  q=a[(a[:,0]>=u)&(a[:,0]<v)]
  print(u,v,'means E S Q A 50 100 150 mu',*np.round(q[:,2:10].mean(0),7))
 if b[-1,0]>=40000:
  print('R654 convention 30-40k median',np.round(np.median(b[(b[:,0]>=30000)&(b[:,0]<=40000),6:9],axis=0),7))
 group[tag]=a
if 'exact' in group:
 print('vs exact time-aligned means and RMS: E S Q A e50 e100 e150 mu')
 for tag in list(group)[1:]:
  n=min(len(group[tag]),len(group['exact']))
  t=group[tag][:n,0];d=group[tag][:n,2:10]-group['exact'][:n,2:10]
  for l,r in [(0,1500),(1500,5000),(5000,10000),(10000,20000),(30000,40000)]:
   if t[-1]<r:continue
   y=d[(t>=l)&(t<r)]
   print(tag,l,r,'mean',*np.round(y.mean(0),8),'rms',*np.round(np.sqrt((y*y).mean(0)),8))
