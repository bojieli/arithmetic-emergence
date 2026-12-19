from pathlib import Path
import json
s=json.loads(Path('summary.json').read_text())
p=json.loads(Path('periodic.json').read_text())
out={}
for law in ('full','blend'):
 for branch in ('lower','upper'):
  label=law+branch
  rows={}
  for ref in ('1','2'):
   for size,flag in (('120',''),('128','large')):
    obs=json.loads(Path(law+ref+flag+'.json').read_text())[branch]['gradient_ratio']
    estimates={k:q['mean'] for k,q in p[ref][size].items()}
    rows[ref+'@'+size]=dict(measured=obs,predicted=estimates,errors={k:obs-q for k,q in estimates.items()})
  out[label]=rows
  print(label,{k:(v['measured'],v['errors']['weighted']) for k,v in rows.items()})
Path('profiles.json').write_text(json.dumps(out,indent=1))
