import run,scaled
from pathlib import Path
import json
run.allcases=scaled.allcases
run.Path=lambda f:Path('scaled.bin')
rows=run.analyze()
print('peak',max(max(r['peak']) for r in rows))
for r in rows:r['relative']=run.score([[z/r['eps'] for z in pair] for pair in r['z']])
for e in sorted({r['eps'] for r in rows},reverse=True):
 select=[r for r in rows if r['eps']==e]
 for nz in (True,False):
  active=[r for r in select if r['target']!=None and bool(r['b'])==nz]
  print(e,int(nz),len(active),*[sum(r[key][1]==r['target'] for r in active) for key in ['new','relative']],
        'blank',sum(not r['new'][0] for r in active),'min/eps',min(abs(z)/e for r in active for z in r['z'][2 if nz else 1][:2]),'maxerr',max(r['error'] or 0 for r in active))
omit=[r for r in rows if r['target']==None]
print('omissions',len(omit),sum(r['relative'][0]!=None for r in omit))
Path('scaled.json').write_text(json.dumps(rows,default=lambda z:[z.real,z.imag],allow_nan=False,separators=(',',':'))+'\n')
