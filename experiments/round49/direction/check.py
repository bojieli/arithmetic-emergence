from pathlib import Path
import math,json
ref=[list(map(float,z.split())) for z in Path('../../round47/carrier/baseline.txt').read_text().splitlines()]
ref=[a for a in ref if a[:3]==[80,481,.4] and a[3]<=120]
obs=[list(map(float,z.split())) for z in Path('check.txt').read_text().splitlines()]
assert len(ref)==len(obs)==121
# Check the overlapping full time series, including phase on the circle.
err={}
for name,i,j in [('W',4,9),('energy',6,10),('coreZ',7,13),('carrier_phase',8,14),('carrier_amp',9,15),('tag_phase',10,16),('tag_amp',11,17),('tag_weight',12,11)]:
    err[name]=max(abs(math.remainder(a[i]-b[j],math.tau) if 'phase' in name else a[i]-b[j]) for a,b in zip(ref,obs))
print(err)
assert max(err.values())<1e-7
Path('check.json').write_text(json.dumps(err,indent=2)+'\n')
