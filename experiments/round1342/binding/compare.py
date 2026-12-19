import csv,base64,json,subprocess
from pathlib import Path
a=[x for x in csv.DictReader(open('summary.csv')) if float(x['amp'])==1 and x['noise']=='1e-06']
checks=[]
for f in sorted(Path('../../round1301/equilibrium/results').glob('*/*_84.out')):
 s,h,d=map(float,f.stem.split('_')[:3])
 if s not in (1.25,1.5):continue
 code="""import numpy as np,hashlib,json
a=np.memmap('%s.raw',dtype='<f8',mode='r',shape=(9601,5,388))
z=a[:,:,5:9:2]+1j*a[:,:,6:9:2]-1j*(a[:,:,384::2]+1j*a[:,:,385::2])/np.array([.4156269377774534,.3594356706798569])
p=np.unwrap(np.angle(z),axis=0)
q=(p[4800:]-p[2400:-2400])/(p[2400]-p[0])-1
print(json.dumps([hashlib.sha256(a).hexdigest(),np.column_stack((abs(q).max(axis=0),abs(q[:,:,0]-q[:,:,1]).max(axis=0),a[:,:,2].min(axis=0)/a[0,:,1],abs(a[:,:,4]/a[0,:,4]-1).max(axis=0))).tolist()]))
"""%f.stem
 cmd='cd /dev/shm/ae1301 && echo '+base64.b64encode(code.encode()).decode()+'|base64 -d|python3'
 digest,rows=json.loads(subprocess.check_output(['mier-connect','ssh',f.parent.name,'--',cmd]))
 assert digest==json.loads(f.read_text())['sha256']
 for e,row in zip([0,.001,.003,.006,.01],rows):
  x,=[r for r in a if tuple(float(r[k]) for k in ['scale','h','dt','eps'])==(s,h,d,e)]
  checks.append([abs(t-float(x[k])) for t,k in zip(row,['ordinary','central','firstpair','retention','charge'])])
print(len(checks),'cases',*[max(v) for v in zip(*checks)])
assert len(checks)==30 and max(map(max,checks))<1e-7
