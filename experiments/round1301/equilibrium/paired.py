from pathlib import Path
import subprocess,base64,concurrent.futures,json,csv,math
code="""import numpy as np, pathlib,json,hashlib
out={}
for name in NAMES:
 f=pathlib.Path('/dev/shm/ae1297')/name
 data=f.with_suffix('.raw').read_bytes()
 a=np.frombuffer(data,dtype='<f8').reshape(9601,5,388)
 q=a[:,:,5:9:2]+1j*a[:,:,6:9:2]
 v=a[:,:,384::2]+1j*a[:,:,385::2]
 z=(q-1j*v/[.4156269377774534,.3594356706798569])/2
 p=np.unwrap(np.angle(z),axis=0)
 rate=(p[2400,0]-p[0,0])/1200
 err=(p[4800:]-p[2400:-2400])/rate/1200-1
 out[name]=[hashlib.sha256(data).hexdigest(),np.abs(np.concatenate([err,err[:,:,:1]-err[:,:,1:]],axis=2)).max(axis=0).tolist()]
print(json.dumps(out,allow_nan=False))"""
def sync(host):
 root=Path('../../round1297/directional/results')/host
 d=Path('baseline')/host;d.mkdir(exist_ok=True,parents=True)
 names=[f.name for f in root.glob('*.out') if not (d/f.name).exists()]
 if not names:return
 cmd='echo '+base64.b64encode(code.replace('NAMES',repr(names)).encode()).decode()+' | base64 -d | python3'
 data=json.loads(subprocess.check_output(['mier-connect','ssh',host,'--',cmd],timeout=120))
 assert set(data)==set(names)
 for name,(digest,err) in data.items():
  assert digest==json.loads((root/name).read_text())['sha256']
  (d/name).write_text(json.dumps(err))
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(sync,['cloudml','cloudml2','cloudml4','cloudml5']))
rows=[]
for f in sorted(Path('results').glob('*/*.out')):
 scale,rest=f.name.split('_',1)
 b=Path('baseline')/f.parent.name/('1.25_'+rest)
 if not b.exists():continue
 rates=json.loads(b.read_text())
 for x,r in zip(json.loads(f.read_text())['rows'][::8],rates,strict=True):
  assert x['window']==0
  rows.append(dict(scale=scale,h=x['h'],dt=x['dt'],seed=x['seed'],eps=x['eps'],before_pair=r[2],after_pair=x['pair'],before_worst=max(r),after_worst=max(x['rate0'],x['rate1'],x['pair'])))
print(len(list(Path('baseline').glob('*/*.out'))),'Gaussian batches verified,',len(rows)//5,'of 288 paired')
if rows:
 with open('paired.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for key in sorted(set((r['scale'],r['h'],r['dt'],r['eps']) for r in rows)):
  a=[r for r in rows if (r['scale'],r['h'],r['dt'],r['eps'])==key]
  print(key,len(a),'pair improved, before pass, after pass',sum(r['after_pair']<r['before_pair'] for r in a),sum(r['before_worst']<=.0005 for r in a),sum(r['after_worst']<=.0005 for r in a))
