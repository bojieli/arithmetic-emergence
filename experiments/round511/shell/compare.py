import numpy as np,csv
from pathlib import Path
with open('../../round504/gradient/retarded.csv') as fd:
    rows=list(csv.DictReader(fd))
with open('table.csv') as fd:
    shell=list(csv.DictReader(fd))
def key(a):
    return (a.get('tag',a.get('p')),a['kind'],a['j'],a['side'],a['h'],a['dt'])
ref={key(q):q for q in rows if q['start']=='900' and q['width']=='40'}
for a in shell:
    if a['kind']=='rest' or a['N']!='64' or a['step']!='1' or int(a['R'])!=(88 if a['tag'][int(a['side'])]=='a' else 108):continue
    if key(a) not in ref:continue
    q=ref[key(a)]
    print(*key(a),'phase',float(a['me'])-float(q['measured'])*1e6,'kin',float(a['kinetic'])-float(q['kinetic'])*1e6,'ext',float(a['external'])-float(q['retarded'])*1e6)
