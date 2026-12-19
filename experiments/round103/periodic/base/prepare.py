from pathlib import Path
import json
src=Path('../../round99/long')
Path('matter.cu').write_text((src/'matter.cu').read_text())
s=(src/'launch.py').read_text().replace('phase.sha256','test.sha256').replace('[0,1]','[5]')
Path('launch.py').write_text(s)
v=json.loads((src/'cases.json').read_text())
Path('cases.json').write_text(json.dumps([v[1] for _ in range(6)],indent=1)+'\n')
