import json
from pathlib import Path
z=json.loads(Path('previous.json').read_text())
w=[x for x in z['cases'] if x['scale']==4]
z['cases']=[dict(x,sub=8) for x in w]+[dict(x,sub=16) for x in w if x['index'] in (3,6)]
Path('design.json').write_text(json.dumps(z,indent=2)+'\n')
