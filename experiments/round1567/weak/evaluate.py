from pathlib import Path
import csv,json
ref={(int(r['seed']),float(r['h'])):r['accepted']=='True' for r in csv.DictReader(open('../../round1554/transfer/summary.csv')) if float(r['eps'])==.002}
seen=set()
for f in sorted(Path('results').glob('*/*/*.out')):
 r,=json.loads(f.read_text())
 k=r['seed'],r['h']
 if k not in ref:continue
 assert k not in seen and ref[k]==r['old']
 seen.add(k)
 print(r)
print(len(seen),'of 24 batches')
