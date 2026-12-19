from pathlib import Path
import csv,json
def rows(root):
 for p in Path(root).glob('*/*/*.out'):
  for x in json.loads(p.read_text()):
   yield (p.parts[-3],x['h'],x['dt'],x['pct'],x['eps']),x
refs=dict(rows('../../round1436/work/results'))
data={}
errors=[]
for k,x in rows('results'):
 if k not in refs:continue
 assert k not in data and x['rms']<.001 and x['resid']<.01
 for label in ['direct','feedback']:
  errors.append(abs(x[label+'_even']+x[label+'_alias']-refs[k][label]))
 data[k]=dict(run=k[0],**x)
assert max(errors,default=0)<1e-9
print(len(data)//2,'of 48 batches',len(errors),'checks',max(errors,default=0))
if data:
 with open('paths.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=next(iter(data.values())))
  w.writeheader()
  for k,x in sorted(data.items()):
   w.writerow(x)
   if k[3] in [70,95,100] and not k[4]:print(k,*['%.6g'%x[t] for t in 'direct_even direct_alias feedback_even feedback_alias'.split()])
