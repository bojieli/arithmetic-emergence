from blind import *
from collections import defaultdict
from statistics import median
raw=Path('blind.txt').read_bytes()
assert hashlib.sha256(raw).hexdigest()==Path('commit.sha256').read_text().split()[0]
def stats(jobs,lines):
 out=defaultdict(list)
 for key,line in zip(jobs,lines,strict=True):
  batch,w,q,h,k,step,sd,peak=key
  u=list(map(float,line.split()));assert len(u)==21
  for i,name in enumerate(['nom','mom','newton']):
   kh,dh,wh,qh,loss,gap,accepted=u[7*i:7*i+7]
   out[batch,sd,name,'known' if w in library else 'outside'].append((w,q,wh,qh,kh-k,dh-step,loss,gap,accepted))
 print('peak',max(j[-1]for j in jobs))
 for k,v in sorted(out.items()):
  total=len(v);forced=sum(r[:2]==r[2:4]for r in v)
  good=sum(r[:2]==r[2:4]and r[-1]for r in v)
  wrong=sum(r[:2]!=r[2:4]and r[-1]for r in v)
  print(*k,total,int(good),int(wrong),int(total-good-wrong),forced,*['%.4g'%x for x in [max(abs(r[4])for r in v),max(abs(r[5])for r in v),median(r[6]for r in v),max(r[6]for r in v),min(r[7]for r in v)]])
  if k[:3]==(0,0,'newton'):
   print('misses',[(int(r[0]),int(r[1]),int(r[2]),int(r[3]))for r in v if bool(r[-1])!=(k[3]=='known') or (r[-1]and r[:2]!=r[2:4])])
 return [[k,v]for k,v in sorted(out.items())]
if __name__=='__main__':
 jobs=json.load(open('key.json'))
 out=stats(jobs,raw.decode().splitlines())
 Path('results.json').write_text(json.dumps(out,separators=(',',':')))
