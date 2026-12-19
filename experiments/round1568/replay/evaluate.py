from pathlib import Path
import sys,csv,json,base64,hashlib,numpy as np
sys.path.insert(0,'../../round1550/matched')
from matched import matched,gains
weights={(int(r['seed']),float(r['h'])):float(r['weight']) if r['weight'] else None for r in csv.DictReader(open('../../round1547/launch/summary.csv')) if float(r['eps'])==.002}
count=0
for f in sorted(Path('results').glob('*/*/*.out')):
 g,=json.loads((Path('../../round1567/weak')/f).read_text())
 k=g['seed'],g['h']
 if k not in weights:continue
 count+=1
 if g['old']:continue
 if not g['accepted']:
  print(k,'unrecovered')
  continue
 r,=json.loads(f.read_text())
 assert r['exact']==g['exact'] and r['speed']['ok']==g['speed']
 o=np.frombuffer(base64.b64decode(r.pop('ages')),dtype='<f8').reshape(56385,2)
 if 'factor' in r:assert hashlib.sha256(o.tobytes()).hexdigest()==r['ageHash']
 site=np.memmap(Path('../../round1517/prospective')/f,dtype='<f8',mode='r',shape=(4,112786,2))[0,:56401]*gains['site'][:2]
 x=json.loads((Path('../../round1516/transfer/results')/f.parent.name/f.name).read_text())['rows'][13]
 assert x['eps']==.002 and x['noise']==1e-5
 z=matched(dict(site=site,observer=o*r.get('factor',1)*gains['observer'][:2]),k[1],weights[k],True)
 safe=r['exact'] and r['quality'] and abs(r['value']-1)<.01 and abs(np.sqrt(r['B']/x['truthB'])-1)<.01 and x['core'] and x['retention']>=.5 and x['energy']<=1e-5 and x['charge']<.001
 print(k,r,z,'passed',bool(safe and g['speed'] and r['adjusted']<.05 and z and z[0]<=.05 and z[-1]<=.0005))
print(count,'of 24 batches')
