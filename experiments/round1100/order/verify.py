from clock import Clock
import csv,numpy as np
from pathlib import Path
def read(n):return list(csv.DictReader(open(n+'.csv')))
ages=read('ages');bounds=read('bounds');late=read('late')
assert len(ages)==8880 and len(bounds)==120 and len(late)==30
ref={(a['f'],a['m'],a['c'],a['h'],a['dt'],a['ref']):a for a in bounds}
assert len(ref)==120
for a in ages:
 if a['signed']=='1' or a['mask'] in ['g16','g20']:continue
 b=ref[tuple(a[k] for k in ('family','motion','case','h','dt','ref'))]
 assert float(b['lo'])-1e-6<=float(a['ppm'])<=float(b['hi'])+1e-6
 if a['case'] in 'AB' and a['ref']=='fixed':
  assert max(abs(float(b['lo'])),abs(float(b['hi'])))<134
  assert a['pass500']=='1'
print('all observed bounded masks lie in their dynamic-programming bounds')
rng=np.random.default_rng(1100);worst=0
for a in late:
 f,c,h,dt=[a[k] for k in ('f','c','h','dt')]
 p=f'{f}_motion_{c}_900_{h}_{dt}.npz'
 w=np.load('vectors/'+p)['w']
 x=np.load('../../round1092/persistence/stable/'+p)['track'][0]
 for d in [100,300,500,680]:
  s=int(a[str(d)+'_start'])
  target=np.sqrt(1-np.diff(x[s:s+d+1])**2).sum()
  i=s;clock=Clock(float(a['w']))
  while True:
   value,amp,projection=clock.receive(w[i])
   assert amp>.05 and projection>.9
   if i==s+d:break
   i=min(i+rng.integers(1,13),s+d)
  error=abs((value/target-1)*1e6-float(a[str(d)+'_worst']))
  worst=max(error,worst)
  assert error<1e-6
print('worst deviation of streaming receiver from batch intervals, ppm',worst)
for c in 'ABCDE':
 rows=[a for a in late if a['c']==c]
 print(c,'required durations for 500 and 100 ppm',*[max(int(a[k]) for a in rows) for k in ['min500','min100']])
