from pathlib import Path
import runpy,csv,numpy as np
ns=runpy.run_path('score.py')
refs={(int(r['seed']),int(r['rep']),float(r['eps'])):r for r in csv.DictReader(open('../..//round1519/repeats/summary.csv'))}
checks=[]
for f in sorted(Path('../../round1519/repeats/results').glob('*/*/*.out')):
 rep=int(f.parent.parent.name);s=int(f.stem.split('_')[-1])
 site=ns['decode'](Path('../../round1476/detector/results/1434')/f.parent.name/f.name,3)['site']
 obs=np.fromfile(f,dtype='<f8').reshape(2,56385,2)*ns['gains']['observer'][:2]
 for i,e in enumerate([.003,.01]):
  ref=refs[s,rep,e]
  row=ns['compare'](dict(site=site[2*i],observer=obs[i]),2/3,ref['other']=='True')
  for tag,label in [('old','prefix'),('new','adjust')]:
   assert str(row[tag+'Pass'])==ref[label+'Pass']
   for name in ['Gap','Late','Individual','Common','Rate']:
    checks.append(abs(row[tag+name]-float(ref[label+name])))
assert len(checks)==640 and max(checks)<1e-8
print(len(checks),'metrics, maximum difference',max(checks),'128 decisions agree')
