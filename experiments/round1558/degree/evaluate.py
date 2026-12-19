import json,csv
from pathlib import Path
refs={int(r['seed']):r for r in csv.DictReader(open('../../round1556/pruning/summary.csv')) if r['accepted']=='False'}
rows=[json.loads(p.read_text())[0] for p in Path('results/1334').glob('*/*.out')]
assert len(rows)==4 and set(refs)=={r['seed'] for r in rows}
for r in sorted(rows,key=lambda r:r['seed']):
 x=refs[r['seed']]
 assert int(x['missing'])==r['original'] and abs(float(x['gap'])-r['gap'])<1e-8
 print(r)
