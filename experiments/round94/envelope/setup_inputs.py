from pathlib import Path
import json
s=json.loads(Path('../../round93/phase/observations.json').read_text())
z=dict(g=s['g'],shifts=s['shifts'],cases=[])
for n,d in [(87,'matter'),(88,'focus'),(90,'persistence')]:
    for i,c in enumerate(json.loads(Path(f'../../round{n}/{d}/cases.json').read_text())):
        z['cases'].append(dict(n=n,i=i,c=c))
Path('inputs.json').write_text(json.dumps(z,indent=1)+'\n')
