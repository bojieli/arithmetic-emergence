from jobs import schedule
from pathlib import Path
import csv,math,statistics
files={f.stem:f for f in Path('results').glob('*/*.out')}
keys={'_'.join(map(str,j)) for _,j in schedule()}
assert set(files)<=keys
print(len(files),'of',len(keys))
stats={};overlap=0;excluded=0
for tag,f in files.items():
 n,t,dt,s,e,b=tag.split('_')
 if t!='1000':continue
 short=files[tag.replace('_1000_','_100_')].read_text().splitlines()
 lines=f.read_text().splitlines()
 assert lines[:96]==short
 overlap+=96
 for m in range(12):
  for j,k in [(6,3),(9,5)]:
   a,b0,c,d=[float(r.split()[-1]) for r in [*short[8*m+k:8*m+k+2],*lines[-96+8*m+k:][:2]]]
   if min(a,b0,c,d)<=1e-285:
    excluded+=1;continue
   stats[int(n),int(b),m,j,int(s),float(dt)]=(math.log2(a/b0),math.log2(c/d),c/a,c)
print('identical prefix rows',overlap,'excluded pairs',excluded)
out=[]
for n,b,m,j in sorted({key[:4] for key in stats}):
 a=[stats.get((n,b,m,j,s,.025)) for s in range(1,9)]
 f=[stats.get((n,b,m,j,s,.0125)) for s in range(1,5)]
 if None in a+f:continue
 med=statistics.median
 out.append(dict(n=n,energy=b,mode=m,j=j,short=med(r[0] for r in a),long=med(r[1] for r in a),gain=med(r[2] for r in a),max_step_slope=max(abs(u[1]-v[1]) for u,v in zip(a,f)),max_step_peak=max(abs(u[3]/v[3]-1) for u,v in zip(a,f))))
with open('paired.csv','w') as f:
 w=csv.DictWriter(f,out[0]);w.writeheader();w.writerows(out)
print('complete groups',len(out))
for r in out:
 if r['n']==101 and r['energy']==1 and r['j']==6:print(*[round(v,5) for v in r.values()])
