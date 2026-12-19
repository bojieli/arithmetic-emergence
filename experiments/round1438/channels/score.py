from pathlib import Path
import csv,json
def rows(root):
 for p in Path(root).glob('*/*/*.out'):
  for x in json.loads(p.read_text()):
   yield (p.parts[-3],x['h'],x['dt'],x['pct'],x['eps']),x
refs=dict(rows('../../round1437/paths/results'))
data={}
errors=[]
for k,x in rows('results'):
 if k not in refs:continue
 assert k not in data and refs[k]['rms']<.001 and refs[k]['resid']<.01
 labels='uniform varying uniform2 mixed varying2 one two'.split()
 x['total']=refs[k]['feedback_even']
 errors.append(abs(sum(x[t] for t in labels)-x['total']))
 data[k]=dict(run=k[0],**x)
assert max(errors,default=0)<1e-9
print(len(data)//2,'of 48 batches',len(errors),'checks',max(errors,default=0))
if data:
 with open('channels.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=next(iter(data.values())))
  w.writeheader()
  for k,x in sorted(data.items()):
   w.writerow(x)
   if k[3] in [70,95,100] and not k[4]:print(k,*['%.6g'%x[t] for t in labels+['total']])
