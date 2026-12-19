import csv,json,math
from pathlib import Path
files=sorted(Path('results').glob('*/*/*.out'));rows=[];fits=[]
print(len(files),'of 48 batches')
for f in files:
 a=json.loads(f.read_text());assert len(a)==100
 for r in a:r['source']=f.parents[1].name
 rows.extend(a)
 for i in range(5):
  z=a[i::5];v=[math.log(x['amp']) for x in z]
  assert [x['end'] for x in z]==list(range(1500,30001,1500))
  slope=sum((t-6.5)*v[t] for t in range(4,10))/17.5
  pred=sum(v[4:10])/6+7.5*slope
  ten=next((x['end'] for x in z[5:] if x['amp']>=10*z[4]['amp']),None)
  r={k:z[0][k] for k in ['source','carrier','beta','h','dt','eps','hit']}
  r.update(ten=ten,slope=slope/1500,fit=abs(pred-v[14]),flat=abs(v[9]-v[14]),growth=math.exp(v[-1]-v[4]))
  fits.append(r)
  if i in [0,3]:print(*r.values())
for name,data in [('summary',rows),('fits',fits)]:
 if data:
  with open(name+'.csv','w') as f:
   w=csv.DictWriter(f,data[0]);w.writeheader();w.writerows(data)
