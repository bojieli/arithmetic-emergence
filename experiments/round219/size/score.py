from blind import *
from collections import defaultdict,Counter
from statistics import median
p=Path('predictions.json')
assert hashlib.sha256(p.read_bytes()).hexdigest()==Path('commit.sha256').read_text().split()[0]
keys=json.load(open('keys.json'))
records=json.load(open('records.json'))
pred=json.load(open(p));group=defaultdict(list)
true=solve({(L,m,hh,gamma)for tag,L,m,q,h,gamma,six,peak in keys if six for hh in [h,-h]})
err=[];reduced=[]
for key,record in zip(keys,records,strict=True):
 tag,L,m,q,h,ga,six,_=key
 if not six:continue
 for sign,j in [(1,2),(-1,4)]:
  err.append(abs(first(L,m,sign*h,ga)-record[j]))
  reduced.append(math.dist(true[L,m,sign*h,ga],record[j:j+2]))
print('max first identity error',max(err),'two-tick reduction error',max(reduced),'peak',max(j[-1]for j in keys))
for i,sd,v in pred:
 tag,L,m,q,h,ga,six,_=keys[i]
 if sd==0:
  if tag=='matched':print('matched',m,q,ga,records[i][2:4],v[1:5])
  if tag=='linear':print('linear',m,q,records[i][2:4],v[:3])
  if tag=='none':assert not any(p[0] for p in v[:3])
  if tag in ['fixed','zero','random','extra']:
   group[tag,h].append((v,m,ga))
   group['all',h].append((v,m,ga))
 if tag in ['random','extra'] and h==4:group['noise',sd].append((v,m,ga))
def show(r):
 N=len(r)
 out=[]
 for j in [0,1,2]:
  right=sum(v[j][0]==m for v,m,ga in r);wrong=sum(v[j][0]!=0 and v[j][0]!=m for v,m,ga in r)
  out.append([right,wrong,N-right-wrong,sum(v[j][1]==m for v,m,ga in r)])
 valid=[v[3]for v,m,g in r]
 return [N,out,[min(valid),median(valid),max(valid)],*[max((abs(v[k]-g)for v,m,g in r if v[k]!=None),default=None)for k in (4,5)]]
stats={}
for (tag,h),rows in group.items():
 vals=show(rows)
 stats[str((tag,h))]=vals
 print(tag,h,*vals)
 for v,m,g in rows:
  if tag=='all'and h==4 and (v[1][0]!=m or v[2][0]!=m):print('failed',m,g,v[1:3])
Path('results.json').write_text(json.dumps(stats))
