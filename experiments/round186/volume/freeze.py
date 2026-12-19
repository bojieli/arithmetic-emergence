from pathlib import Path
import json
source=Path('../../round163/image')
x=json.loads((source/'results.json').read_text())
cfg=json.loads((source/'inputs.json').read_text())
base=json.loads(Path('predictions.json').read_text())
out=[]
for i in range(8):
 for k in ('q','r','i','amp'):
  assert base[i//2][k]==cfg[8+i//2][k]
 m={d:{a:x['cases'][str(i+b)][str(d)][c]['dv']*.032**2 for a,b,c in [('large',16,'central'),('periodic150',16,'total'),('small',0,'total'),('projected',0,'central')]} for d in (-30,-24,24,30)}
 out.append(m)
Path('forecast.json').write_text(json.dumps(out,indent=2)+'\n')
