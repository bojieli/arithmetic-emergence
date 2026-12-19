from decimal import Decimal as D
from pathlib import Path
import json
def load(name):return json.loads(Path(name+'.json').read_text())
a,b=load('exact'),load('isolated')
for tag,row in b.items():
 N,m,g=map(int,tag.split('/'))
 assert D(row['relative'])<D('1e-34') and D(row['obs'])>0
 if g==1:
  assert row['obs']==a[f'{N}/{m}']['obs']
  assert D(row['terms']['1'])>0
 else:assert D(row['terms']['1'])==0
print('checked',len(b),'high precision totals')
print('largest discrepancy',max(D(row['relative']) for row in b.values()))
