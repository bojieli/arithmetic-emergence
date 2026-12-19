import json
from pathlib import Path
files=sorted(Path('results').glob('*/*/*.out'))
print(len(files),'of 24 batches')
for f in files:
 for r in json.loads(f.read_text()):
  print(f.stem,r['site'],r['delay'],r['ok'],*[r[k]['odd'] for k in ['cal','raw']],r['cal']['relative'],r['cal']['even'],*[max(max(s[k]) for s in r['scores']) for k in ['short','standard']])
