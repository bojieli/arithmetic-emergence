from acquire import *
from collections import Counter
from math import floor
def verify(fn):
 for line in Path(fn).read_text().splitlines():
  h,name=line.split()
  assert sha256(Path(name).read_bytes()).hexdigest()==h
for fn in ['protocol.sha256','secondary.sha256','commit.sha256','secondcommit.sha256']:verify(fn)
pred=json.loads(Path('predictions.json').read_text())|json.loads(Path('secondary.json').read_text())
assert all(len(r)==39 for r in pred.values())
tags=[]
for j in design():
 a,b,g,k=j[2],j[3],j[6],j[15]
 target=a*b%5 if k==3 and g else None
 tags.append(dict(a=a if k&1 else -1,b=b if k&2 else -1,g=g,answer=target))
data=array('d',Path('frames.bin').read_bytes())
assert len(data)==39*9126
print('peak',max(data[::9126]))
results=[]
for name,rows in pred.items():
 live=[(r,z['answer'],z['a'],z['b']) for r,z in zip(rows,tags) if z['answer']!=None]
 omissions=[r for r,z in zip(rows,tags) if z['answer']==None and z['g']]
 nulls=[r for r,z in zip(rows,tags) if not z['g']]
 print(name)
 for key in ['label','strict','wrongref']:
  errors=Counter(None if r[key]==None else (r[key]-target)%5 for r,target,a,b in live)
  print(' ',key,errors,'false omissions',sum(r[key]!=None for r in omissions),'false zero',sum(r[key]!=None for r in nulls))
 print('  failures',[(a,b,r['label'],t)for r,t,a,b in live if r['label']!=t])
 for fld in ('a0','b1','v'):
  print(' ',fld,*['%.5g'%v for v in [min(r[fld] for r,t,a,b in live),max(r[fld] for r,t,a,b in live),max(r[fld] for r in omissions),max(r[fld] for r in nulls)]])
 print('  phase margin all',min(.5-abs((r['phase']-2*t+2.5)%5-2.5) for r,t,a,b in live))
 print('  B1 median by row',*[sorted(r['b1']for r,t,a,b in live if b==i)[2]for i in range(5)])
 if name=='offset':print('  expected offset',sum(r['label']==(t-b)%5 for r,t,a,b in live))
 for tag,r in zip(tags,rows):results.append(dict(**tag,**r,method=name))
Path('results.json').write_text(json.dumps(results,separators=(',',':'))+'\n')
