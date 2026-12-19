from pathlib import Path
import json
source=Path('analyze.py').read_text().split("if __name__")[0].replace('38401','19201').replace('16801,None','7201,None').replace('(9600,14400,19200)','(9600,)')
exec(source)
path=next(Path('../ae1560').glob('*_3801.raw'))
data=json.loads(path.with_suffix('.out').read_text())
digest,rows=run(str(path))
ref,limits=horizon(str(path))
assert ref==digest==data['sha256']
for r,b in zip(rows,data['rows'],strict=True):
 for k,v in b.items():assert v==r[k] or (isinstance(v,float) and abs(v-r[k])<1e-8)
print(json.dumps(limits))
