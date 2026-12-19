from pathlib import Path
import json
raw=json.load(open('groups.json'))
for group,rows in raw.items():
 for z in rows:
  j=z['job']; q,a,b=j[1:4]
  assert z['want']==(a*b%5 if min(a,b)>=0 and j[6] else 5)
  if group!='twist':assert q==1
  elif min(a,b)>=0:
   assert q==-1
   for u in z['normal']:assert u['label']==q*a*b%5
new=Path('score.py').read_text().replace('exec(Path(\'original.py\').read_text()',"""exec(Path('original.py').read_text().replace('want=j[2]*j[3]%5','want=j[1]*j[2]*j[3]%5')""")
exec(new.split("if __name__==")[0])
ref=json.load(open('primary.json'))[0]
new=study([ref]+[x for x in json.load(open('holdout.json'))if x[0][1]==-1])
for x,y in zip(raw['twist'],new):
 for i in [0,1]:
  assert x['normal'][i]['label']==y['normal'][i]['label']
  if x['want']!=5:
   assert x['normal'][i]['report']==y['normal'][i]['report']
   assert passing(y,'normal',i)
Path('signed.json').write_text(json.dumps(new))
