from pathlib import Path
import json
rows=[]
for c in json.loads(Path('ratio.json').read_text()):
 for r in c['runs']:
  watch=next((i for i,v in enumerate(r['frames']) if max(v[3][:3])>1e-11),None)
  accepted=watch!=None and watch==r['relative']
  pred=r['frames'][watch][0] if accepted else None
  ok=(watch==r['t'] and pred==r['target']) if c['name']=='mask3' else pred==None
  rows.append(dict(N=c['N'],mask=c['name'],a=r['a'],b=r['b'],watch=watch,accepted=accepted,pred=pred,correct=ok))
print(len(rows),sum(r['correct'] for r in rows),sum(r['accepted'] for r in rows))
Path('stop.json').write_text(json.dumps(rows,indent=1))
