from pathlib import Path
import json
c={(x['site'],x['n']):x['c'] for x in json.loads(Path('fit.json').read_text())}
base='coeff='+repr(c)+'\n'+Path('common.py').read_text()+Path('evaluate.txt').read_text()
Path('remote.py').write_text(base)
