from pathlib import Path
import os,sys,json
sys.path.insert(0,str(Path('../../round99/long').resolve()))
from phase import rephase
a=json.loads(Path('cases.json').read_text())
d={v['amp']:rephase(i) for i,v in enumerate(a) if Path(f'packet{i}.txt').exists()}
p=Path.cwd()
try:
 os.chdir('../../round103/periodic')
 d[70]=rephase(5)
finally:
 os.chdir(p)
d=dict(sorted(d.items()))
Path('rephased.json').write_text(json.dumps(d,indent=2)+'\n')
for i,v in d.items():print(i,v['min_corr'],v['max_residual'],v['passed'])
