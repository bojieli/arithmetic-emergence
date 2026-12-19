import json
from pathlib import Path
c={r['site']:r['c'] for r in json.loads(Path('fit.json').read_text())}
Path('remote.py').write_text('coeff='+repr(c)+'\n'+Path('common.py').read_text()+Path('evaluate.txt').read_text())
