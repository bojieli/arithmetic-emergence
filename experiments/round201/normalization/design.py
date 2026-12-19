from pathlib import Path
import json
from config import *
m=Path('forecast.py').read_text()
exec(m[:m.index('def forecast')].replace('f=.6422419439333076*ref/E','f=.05**2'))
a=json.loads(Path('predictions.json').read_text())[:4]
b=json.loads(Path('inputs.json').read_text())[5:12]
def fine(n):
 x=scan(n,[0.,1.,1.,1.,1.,1.,1.])
 return [{k:r[k] for k in ('ref','q','i','r','v','amp','c','fraction')} for r in (x[0],x[3])]
out=[]
for n,N,rows in ((1,600,a),(2,1200,b),(3,1200,fine(3)),(4,1600,fine(4))):
 assert all(u['ref']==n for u in rows)
 out.append(dict(ref=n,N=N,launch=rows,cell=mode(1,0,1)[4],K=K,fp=[fp(i) for i in range(4)]))
Path('design.json').write_text(json.dumps(out,indent=2)+'\n')
