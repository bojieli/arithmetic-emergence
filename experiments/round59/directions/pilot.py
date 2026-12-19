"""Assisted reference for the second input. See pilot-protocol.md."""
from bounds import upper
from run import *
def phase(z,p):
 if min(abs(z),abs(p))<=1e-12:return None
 d=z*p.conjugate()/abs(p)
 return 3*round(5*cmath.phase(d*d)/math.tau)%5
def spatial(r):
 return all(v for g,v in r['volume']['gates'].items() if g!='decode')
def score(rows,blank,t):
 def row(a,b):return rows[blank,a,b,t]
 def get(a,b):return complex(*row(a,b)['signal'])
 h=dict(t=t,blank=blank,n=20,nz=16,direct=0,assisted=0,common=0,mismatch=0,nz_direct=0,nz_assisted=0,signal_joint=0,both_joint=0,ceiling=0)
 for a in range(5):
  h['ceiling']+=upper([row(a,b) for b in range(1,5)])
  for b in range(1,5):
   z=get(a,b);k=a*b%5
   direct=row(a,b)['correct'];assisted=phase(z,get(a,0))==k
   h['direct']+=direct;h['assisted']+=assisted
   h['common']+=phase(z,get(0,0))==k
   h['mismatch']+=phase(z,get((a+1)%5,0))==k
   if a:h['nz_direct']+=direct;h['nz_assisted']+=assisted
   if not blank and assisted and spatial(row(a,b)):
    h['signal_joint']+=1;h['both_joint']+=spatial(row(a,0))
 if blank:h['signal_joint']=h['both_joint']=None
 assert max(h['assisted'],h['mismatch'],h['common'],h['direct'])<=h['ceiling']
 return h
out=[]
for axis,m in [(0,150),(0,300),(1,300),(2,300)]:
 if not Path(f'{axis}-{m}.txt').exists():continue
 rows=load(axis,m)
 for blank in (0,1):
  records=[score(rows,blank,t) for t in range(180,301,15)]
  totals={k:sum(r[k] for r in records) for k,v in records[0].items() if v!=None and k not in ('t','blank')}
  out.append(dict(axis=axis,m=m,blank=blank,records=records,totals=totals))
  print(axis,m,blank,totals)
  if not blank:print([(r['direct'],r['assisted'],r['both_joint']) for r in records])
if len(out)==8:Path('pilot.json').write_text(json.dumps(out,indent=1)+'\n')
