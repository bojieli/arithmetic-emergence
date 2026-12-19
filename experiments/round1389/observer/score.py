from pathlib import Path
import json,csv,statistics
rows=[];checks=[];done=0
for f in sorted(Path('results/1370').glob('*/*.out')):
 ref=Path('../../round1385/agreement')/f
 if not ref.exists():continue
 prev={(x['eps'],x['noise'],x['detector'],x['c']):x['peak'] for x in json.loads(ref.read_text()) if x['eps'] in (0,.006) and x['c']!=7500 and x['method']=='end' and x['peak']!=None}
 data=json.loads(f.read_text())
 assert len(data)==len(prev)*2
 for x in data:
  if x['method']=='raw':checks.append(abs(x['peak']-prev[x['eps'],x['noise'],x['detector'],x['c']]))
 rows+=data;done+=1
assert max(checks,default=0)<1e-7
print(done,'of 24 batches',len(checks),'endpoint checks',max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 groups={}
 for x in rows:
  key=tuple(x[k] for k in ('beta','h','dt','eps','noise','c'))
  groups.setdefault(key,{})[x['detector'],x['method']]=x
 for c in (1200,15000):
  for noise in (1e-6,1e-5):
   dev=[];valid=0
   for k,g in sorted(groups.items()):
    if k[-2:]!=(noise,c) or ('inferred','raw') not in g:continue
    a=g['inferred','raw'];b=g['inferred','spatial'];z=g['known','spatial']
    valid+=b['valid']
    dev.append(abs(b['peak']-z['peak']))
    if noise==1e-6:print(k[:4],c,'raw corrected known best individual pair valid',*[round(v,7) for v in (a['peak'],b['peak'],z['peak'],b['best'],b['individual'],b['pair'])],b['valid'])
   print(c,noise,'valid, available, total',valid,len(dev),done*2,'median peak difference',statistics.median(dev) if dev else None)
