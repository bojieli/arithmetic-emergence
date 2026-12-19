from pathlib import Path
import json
src=Path('../../round103/periodic')
for f in ['prior.json','matter.cu']:Path(f).write_text((src/f).read_text())
s=(src/'launch.py').read_text().replace('extended.sha256','test.sha256').replace('[5,0]','[0,1,2,3]')
Path('launch.py').write_text(s)
c=json.loads((src/'cases.json').read_text())[5]
Path('cases.json').write_text(json.dumps([dict(c,amp=x) for x in (60,80,50,100)],indent=1)+'\n')
