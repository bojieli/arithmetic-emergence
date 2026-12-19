from pathlib import Path
import numpy as np,base64,subprocess,json,hashlib,sys,csv
sys.path.insert(0,'../../round1550/matched')
from matched import gains,baseline,matched,decode
f,=Path('../../round1434/spatial/results').glob('*/*_0.6666666666666666_*_3304.out')
code='names='+repr([f.name])+'\n'+Path('remote.py').read_text()
cmd='cd /dev/shm/ae1434 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
digest,items=json.loads(subprocess.check_output(['mier-connect','ssh',f.parent.name,'--',cmd],timeout=150))[f.name]
assert digest==json.loads(f.read_text())['sha256']
name=Path('results/1434')/f.parent.name/f.name
orig=Path('../../round1515/readings')/name
obs=np.fromfile(orig,dtype='<f8').reshape(3,56385,2)
meta=json.loads(orig.with_suffix('.json').read_text())
site=decode(Path('../../round1476/detector')/name,3)['site']
refs={float(r['eps']):r for r in csv.DictReader(open('../../round1547/launch/summary.csv')) if int(r['seed'])==3304 and float(r['h'])==2/3}
assert len(refs)==3
for e,s,y,m,r in zip([.003,.006,.01],site,obs,meta,items[1:],strict=True):
 assert all(m[k]==r[k] for k in m)
 assert r['ageHash']==hashlib.sha256(y.tobytes()).hexdigest()
 x=refs[e];w=float(x['weight'])
 for factor,calc in [(1,baseline),(r['factor'],matched)]:
  z=calc(dict(site=s,observer=y*factor*gains['observer'][:2]),2/3,w,True)
  if calc==baseline:assert abs(float(x['gap'])-z[0])<1e-8
  print(e,'original' if calc==baseline else 'matched',z[0],z[-1])
