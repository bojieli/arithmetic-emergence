import csv,collections,subprocess,json
from pathlib import Path
key=lambda x:tuple(float(x[k]) for k in ('scale','h','dt','seed','eps','noise'))
ref=collections.defaultdict(list)
for x in csv.DictReader(open('../../round1301/equilibrium/summary.csv')):
 if x['seed']=='84':ref[key(x)].append(x)
program="""import numpy as np,json,sys,hashlib
a=np.memmap(sys.argv[1],dtype='<f8',mode='r',shape=(9601,5,388))
z=a[:,:,5:9:2]+1j*a[:,:,6:9:2]
v=a[:,:,9:13:2]+1j*a[:,:,10:13:2]
q=(z-1j*v/np.array([.4156269377774534,.3594356706798569]))/2
phase=np.cumsum(np.angle(q[1:]*q[:-1].conj()),axis=0)
age=(phase[2399:]-phase[2399])/(phase[2399,0]/1200)
err=(age[2400:]-age[:-2400])/1200-1
print(json.dumps([hashlib.sha256(a).hexdigest(),abs(np.concatenate([err,err[:,:,0:1]-err[:,:,1:2]],axis=2)).max(0).tolist()]))"""
checks=[];deltas=[]
for f in sorted(Path('results').glob('*/*_1_1_84.out')):
 data=json.loads(f.read_text())
 if data['rows'][0]['amp']!=1:continue
 host=f.parent.name
 assert host in ['cloudml','cloudml2','cloudml4','cloudml5']
 import shlex
 digest,rates=json.loads(subprocess.check_output(['mier-connect','ssh',host,'--','cd /dev/shm/ae1342 && python3 -c '+shlex.quote(program)+' '+shlex.quote(f.stem+'.raw')],timeout=60))
 assert data['sha256']==digest
 for i,x in enumerate(data['rows']):
  g=ref[key(x)]
  assert len(g)==4
  for a,b,op in [('retention','retention',min),('charge','drift',max)]:
   checks.append(abs(x[a]-op(float(y[b]) for y in g)))
  for j,(a,b) in enumerate(zip(['ordinary','central','firstpair'],['rate0','rate1','pair'])):
   checks.append(abs(rates[i//2][j]-float(g[0][b])))
   deltas.append(abs(rates[i//2][j]-x[a]))
print('R1301 matched calibration comparisons',len(checks),'of 300, largest discrepancy',max(checks,default=None))
print('Maximum change when using self calibration',max(deltas,default=None))
assert max(checks,default=0)<1e-8
