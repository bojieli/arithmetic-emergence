"""Recheck saved node sets for exact tuning and separately for printed decimal constants."""
import cert as c
from run import conservative
from temporal import err
from pathlib import Path
import json
I=c.I
def dec(t):
 a,b=t.split('.')
 return I(int(a+b))/10**len(b)
def logbig(x):
 return -8*c.logsmall(1/x.sqrt().sqrt().sqrt())
def rounded():
 A,B,K=map(dec,['84.79318771573914','35.209983648649875','.20890894205034952'])
 c.K=K;c.C=(1+K)*12
 x=2+(logbig(A)-4)/125;y=2+(logbig(B)-4)/125
 c.s0=(x+y)/2;c.d=(x-y)/2;c.adj=(2-x)/x
 c.lo=c.lo*K/oldK;c.hi=c.C-c.lo
 c.sub=c.hi-4-K*(3-I(5).sqrt())/2
def checks():
 for group in json.loads(Path('results.json').read_text()):
  for row in group['widths']:
   yield 'spatial',group['interval'],row['n'],row['selected']
 for row in json.loads(Path('temporal.json').read_text())['bounds']:
  yield 'temporal',row['interval'],row['degree'],row
def test(kind,interval,n,row):
 nodes=row['nodes']
 assert len(nodes)==n+2 and nodes==sorted(set(nodes)) and all(isinstance(t,int) and 0<=t<=c.DEN for t in nodes)
 base=c.lo if interval=='full' else c.sub
 v=err(base,nodes) if kind=='temporal' else c.bound(base,nodes)[0]
 assert 0<v.l<=v.r and v.r-v.l<10**42
 return conservative(v)
oldK=c.K
if __name__=='__main__':
 rows=list(checks())
 for r in rows:assert test(*r)==r[-1]['certified']
 rounded()
 extra=[]
 for r in rows:
  saved=r[-1]['certified'];new=test(*r)
  bound=min(saved,new)
  assert abs(float(new)/float(saved)-1)<1.e-6
  out=dict(kind=r[0],interval=r[1],degree=r[2],printed=new,minimum=bound)
  print(*out.values());extra.append(out)
 Path('verification.json').write_text(json.dumps(extra,indent=1)+'\n')
