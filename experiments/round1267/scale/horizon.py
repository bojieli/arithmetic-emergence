from pathlib import Path
import csv,math,statistics
sizes=list(range(5,32,2))+[41,51,101]
long=[5,7,9,11,15,19,25,31,41,51]
expected={f'{n}_{t}_{dt}_{s}' for t,seq,count in [(100,sizes,8),(1000,sizes,16),(10000,long,4)] for n in seq for dt in [.05,.025] for s in range(1,count+1)}
expected.update(f'{n}_100_{dt}_1' for dt in [.0125,.00625,.003125] for n in sizes)
files={p.stem:p for p in Path('results').glob('*/*.out')}
assert set(files)==expected and len(files)==947
out=[]
for n in long:
 for dt in [.05,.025]:
  for s in range(1,5):
   lines=files[f'{n}_10000_{dt}_{s}'].read_text().splitlines()
   for t in (100,1000):
    ref=files[f'{n}_{t}_{dt}_{s}'].read_text().splitlines()
    assert lines[:len(ref)]==ref,(n,t,dt,s)
   for mode in (0,3):
    for j in (0,12):
     series=[[float(lines[k*96+16*mode+j+i].split()[-1]) for k in range(100)] for i in [0,2]]
     a,b=series
     assert all(x>0 and x<=y for v in series for x,y in zip(v,v[1:]))
     out.append(dict(n=n,dt=dt,seed=s,mode=mode,j=j,first99=next(100*(k+1) for k,v in enumerate(a) if v>=a[-1]*.99),ratio=a[-1]/a[9],peak=a[-1],power=math.log2(a[-1]/b[-1])))
with open('horizon.csv','w') as f:
 w=csv.DictWriter(f,out[0]);w.writeheader();w.writerows(out)
for n in long:
 a=[r for r in out if r['n']==n and r['mode']==0 and r['seed']==1]
 b=[r for r in out if r['n']==n and r['mode']==3 and r['j']==12 and r['dt']==.025]
 print(n,'coarse,fine peak ratio to T1000, first99, power, weak power',[(round(r['ratio'],2),r['first99'],round(r['power'],4),round(a[i+1]['power'],4)) for i,r in enumerate(a) if r['j']==0],'weak mixed median',round(statistics.median(r['power'] for r in b),5),'step change',round(a[0]['peak']/a[2]['peak'],4))
