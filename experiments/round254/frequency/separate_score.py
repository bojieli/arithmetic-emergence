from config import *
v=json.loads(Path('separation.json').read_text())
for key,s in v.items():
 if not Path(key+'.json').exists():continue
 observed=json.loads(Path(key+'.json').read_text())['controls']['uniform']['delay']
 print(key,*(round(x*1.e6,6) for x in (observed,s['phase'],s['group'],observed-s['phase'],observed-s['group'])))
