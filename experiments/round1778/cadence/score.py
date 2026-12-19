from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*.out')):
 d=json.loads(f.read_text());print(f.stem,d['overlap'],d['overlap']<1e-10)
