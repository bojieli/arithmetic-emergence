import json
from pathlib import Path
files=sorted(Path('results').glob('*/*/*.out'))
print(len(files),'of 24 batches')
for f in files:
 for r in json.loads(f.read_text()):print(f.stem,*[r[k] for k in ('site','spacing','success','gain','pred','measured','projection','error')])
