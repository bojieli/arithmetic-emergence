from pathlib import Path
import json
src=Path('../../round103/periodic')
for f in ['prior.json','matter.cu']:Path(f).write_text((src/f).read_text())
s=(src/'launch.py').read_text().replace('extended.sha256','test.sha256').replace('[5,0]','[0,1,2]')
Path('launch.py').write_text(s)
c=json.loads((src/'cases.json').read_text())[5]
v=[dict(c,m=m,n=n) for m,n in [(500,1600),(640,1000),(560,1320)]]
assert all(x['m']**2*x['n']*5+256<2**31 for x in v)
Path('cases.json').write_text(json.dumps(v,indent=1)+'\n')
