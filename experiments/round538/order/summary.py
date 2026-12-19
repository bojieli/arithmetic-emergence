import csv,numpy as np
from collections import defaultdict
series=defaultdict(list)
with open('long.csv') as f:
 for y in csv.DictReader(f):
    series[(y['kind'],y['dt'],y['n'],y['mult'],y['noise'],y['col'])].append((y['status'],float(y['adj'])))
assert len(series)==480 and all(len(g)==100 for g in series.values())
print('state dt frames multiplier noise channels correct wrong invalid adjacent')
for key,values in series.items():
 print(*key,*[sum(x==z for x,_ in values) for z in ['correct','wrong','invalid']],round(np.mean([a for _,a in values]),6))
