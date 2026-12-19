from pathlib import Path
import json,csv
rows=[json.loads(f.read_text()) for f in sorted(Path('results').glob('*/*/*.out'))]
print(len(rows),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,list(rows[0]));w.writeheader();w.writerows(rows)
 for x in rows:print(x['seed'],x['h'],x['dt'],x['rms'],x['peak'],x['noisy'],'RMS relative to total and miss',*[(k,round(x[k]/x['rms'],4),round(x[k+'Miss'],4)) for k in ('field','angle','inverse','raw','synthetic')])
