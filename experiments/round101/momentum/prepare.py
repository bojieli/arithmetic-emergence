from pathlib import Path
import json
src=Path('../../round96/core')
s=(src/'original.cu').read_text().split('__global__ void collapse')[0]
Path('matter.cu').write_text(s+Path('momentum.inc').read_text())
Path('launch.py').write_text((src/'launch.py').read_text().replace('[0,1,2,3]','[0,1,2]'))
a=json.loads((src/'cases.json').read_text())
Path('cases.json').write_text(json.dumps([a[i] for i in [0,1,4]],indent=1)+'\n')
