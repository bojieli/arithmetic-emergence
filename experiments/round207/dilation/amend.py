from pathlib import Path
import json
d=json.loads(Path('design.json').read_text())
ids=[]
for i,c in enumerate(d['cases']):
 if c['dilation']==1 and c['scale']==4:
  assert c['sub']==8
  c['sub']=16;ids.append(i)
assert ids==[4,5,6,7,16,17,18,19]
Path('corrected.json').write_text(json.dumps(d,indent=2)+'\n')
s=Path('analyze.py').read_text().replace(' cases=design',""" design.update(json.loads(Path('corrected.json').read_text()))
 cases=design""").replace("c['sub'],c['rotate']","(8 if c['dilation']==1 and c['scale']==4 else c['sub']),c['rotate']").replace('x-data(2)[k]*L','x-data(2,16 if L==1 else 8)[k]*L')
Path('amended_analyze.py').write_text(s)
