import numpy as np,csv
from collections import defaultdict
groups=defaultdict(list)
for a in csv.DictReader(open('../../round511/shell/table.csv')):
 if a['tag']=='ab' and a['kind']=='reverse' and a['side']=='0' and a['N']=='64' and a['step']=='1':
    groups[a['h'],a['dt'],int(a['R'])].append(float(a['subtracted']))
for key in sorted(groups):
 if key[-1] in [80,88,96]:
    x=np.asarray(groups[key])
    print(key,'mean %.5f population SD %.5f min %.5f max %.5f'%(x.mean(),x.std(),x.min(),x.max()))
