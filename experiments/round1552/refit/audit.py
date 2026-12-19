import csv,json
from pathlib import Path
a=list(csv.DictReader(open('summary.csv')))
assert len(a)==len(set((x['seed'],x['eps'],x['rep']) for x in a))==64
checks=[]
for x in a:
 f,=Path('../../round1549/rates/results',x['rep']).glob('*/*_'+x['seed']+'.out')
 m=json.loads(f.read_text())[int(float(x['eps'])==.01)]
 assert m['readout'] and m['adjusted']<.05
 checks.append(m['adjusted'])
print('adjusted readouts',len(checks),max(checks))
print('max absolute unconstrained coupling error',max(abs(float(r['stationary'])-1) for r in a))
