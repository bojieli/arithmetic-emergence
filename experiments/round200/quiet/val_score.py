from array import array
from pathlib import Path
import json,gzip,math,cmath,hashlib
from collections import Counter,defaultdict
raw=Path('validated.bin').read_bytes()
assert hashlib.sha256(raw).hexdigest()==Path('validationcommit.sha256').read_text().split()[0]
v=array('d',raw);keys=list(map(json.loads,gzip.open('freshkey.gz')))
levels=[abs(cmath.exp(1j*i*math.tau/5)+cmath.exp(.181j))for i in range(5)]
def label(r):
 i=min(range(5),key=lambda j:abs(r-levels[j]))
 return i if abs(r-levels[i])<.09 else 5
groups=defaultdict(list)
for p in range(0,len(v),14):
 x=v[p:p+14];m,id,k,t=map(int,x[:4]);time,j,peak=keys[id]
 target=(j[2]*j[3]-j[4]*j[5])%5 if j[6]==15 and j[9] else None
 ctl=j[6]if j[9]else 0
 groups[m,k].append((target,t==time,abs(x[4]-j[15])<.005,abs(x[7]-j[15])<.005,ctl,[label(x[5]),x[6],label(x[8]),x[9],x[12]]))
print('peak',max(k[2]for k in keys))
out={}
for (m,k),rows in groups.items():
 act=[r for r in rows if r[0]!=None];ctrl=[r for r in rows if r[0]==None]
 assert len(act)==625 and len(ctrl)==525
 g=[sum(r[i]for r in act)for i in (1,2,3)];s=[]
 for i in range(5):
  correct=sum(r[-1][i]==r[0]for r in act);wrong=sum(r[-1][i]!=r[0]and r[-1][i]!=5 for r in act)
  false=sum(r[-1][i]!=5 for r in ctrl)
  s.append([correct,wrong,625-correct-wrong,false])
 print(m,k,*g,*[','.join(map(str,u)) for u in s])
 out[str(m)+'-'+str(k)]=[g,s]
Path('validation.json').write_text(json.dumps(out,separators=(',',':')))
