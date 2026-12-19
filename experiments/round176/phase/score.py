from run import *
from pathlib import Path
exec(Path('../../round177/feedback/read.py').read_text())
records={}
for line in gzip.open('data.gz'):
 key,r,n=json.loads(line)
 assert len(r)==4 and all(abs(row[0]-t)<1e-9 for row,t in zip(r,[29.4,29.4,37.4,38.5]))
 records[tuple(key)]=r,n
assert len(records)==240
for (i,d,m),(r,n) in records.items():
 if m>0:assert r[0]==records[i,d,-1][0][0]
out=[]
for m in [-1,2,4]:
 for slot,ch in [(2,1),(3,0),(2,0),(3,1)]:
  rows=[]
  for i,(q,states)in enumerate(blocks):
   for d in range(2):
    a,v=states[d][:2];u,w=states[1-d][:2]
    assert q==a*v%5==u*w%5
    want=(u*v if m==2 else a*w if m==4 else a*v)%5
    if m>0:assert want!=q
    here=records[i,d,m][0][slot];orig=records[i,d,-1][0][slot]
    fresh=records[i,d,-m if m>0 else -1][0][slot]
    frozen=here[:22]+orig[22:26]+here[26:]
    result,base,fixed=[read(r,1,ch)for r in (here,fresh,frozen)]
    c=lambda r:complex(*r[18+2*ch:20+2*ch])
    rows.append([i,d,want,result[0],base[0],fixed[0],abs(c(here)/c(fresh)-1),math.remainder(result[4]-2*want,5),result[1],base[1]])
  print(m,slot,ch,'actual,hybrid,frozen',*[sum(r[j]==r[2]for r in rows)for j in [3,4,5]],'blank',sum(r[3]==5 for r in rows),'worst',max(r[6]for r in rows))
  out.append([m,slot,ch,rows])
Path('results.json').write_text(json.dumps(out))
