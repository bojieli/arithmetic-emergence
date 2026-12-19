import csv
from collections import defaultdict
from pathlib import Path
rows=list(csv.DictReader(open('scores.csv')))
assert len(rows)==1008
for method in ['positive','raw']:
 for model in ['reduced','native']:
  for tag in ['all','post','tail']:
   for d in [24,48,96,144,192,224]:
    z=[x for x in rows if (x['k'],x['method'],x['d'],x['tag'])==(model,method,str(d),tag)]
    assert len(z)==6
    print(method,model,tag,d,sum(int(x['ok']) for x in z),*(round(max(float(x[k]) for x in z),5) for k in ['peak','offset','pair']),round(min(float(x['ret']) for x in z),5),*(round(float(x['peak']),2) for x in z if x['h']=='0.25'))
