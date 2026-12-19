from pathlib import Path
import statistics,math,csv
files=list(Path('results').glob('*/*.out'))
out=[]
for n in [*range(5,32,2),41,51,101]:
 for t,count in [(100,8),(1000,16),(10000,4)]:
  for dt in [.05,.025]:
   fs=[f for f in files if f.name.startswith(f'{n}_{t}_{dt}_')]
   if len(fs)!=count:continue
   data=[[float(r.split()[-1]) for r in f.read_text().splitlines()[-96:]] for f in fs]
   for mode in range(6):
    for j in [0,4,8,12]:
     peaks=[r[mode*16+j] for r in data]
     slopes=[math.log2(r[mode*16+j]/r[mode*16+j+2]) for r in data if min(r[mode*16+j],r[mode*16+j+2])>1e-285]
     if len(slopes)!=count:continue
     out.append(dict(N=n,T=t,dt=dt,mode=mode,j=j,seeds=count,peak=statistics.median(peaks),pmin=min(slopes),pmedian=statistics.median(slopes),pmax=max(slopes)))
with open('robust.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=out[0]);w.writeheader();w.writerows(out)
for r in out:
 if r['N'] in [5,11,31,101] and r['j']==12 and r['dt']==.025 and r['mode'] in (0,3,5):
  print(*list(r.values())[:4],*[round(r[k],5) for k in ['pmin','pmedian','pmax']])
