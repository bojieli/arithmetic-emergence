from run import *
from collections import Counter,defaultdict
def staircase(u,bits):
 scale=1<<(bits-8)
 out=[]
 peak=0.
 prev=None
 amplitude=0.
 for t in range(112):
  v=u[t*502:t*502+500]
  p=sum((round(x*scale)/scale)*w for x,w in zip(v,weights))
  cand=None
  value=0.
  for j,c in enumerate(rot):
   q=p*c
   if abs(q.imag)<gate*abs(q.real):
    cand=j
    value=abs(q.real)
    break
  if cand is not None and prev==cand and min(amplitude,value)>peak:
   peak=min(amplitude,value)
   out.append((peak,cand))
  prev,amplitude=cand,value
 return out
def status(row,code):
 d,i,_=row
 a,b=i//6%6-1,i%6-1
 if min(a,b)<0:return 'quiet' if code is None else 'false'
 if code is None:return 'abstain'
 return 'hit' if code==a*b%5 else 'wrong'
def score(rows,theta):
 return dict(Counter(status(r,next((j for x,j in r[2] if theta<x),None)) for r in rows))
def sweep(rows):
 active=[]
 controls=[]
 events=defaultdict(Counter)
 scores=Counter()
 for r in rows:
  d,i,stair=r
  cutoff=stair[-1][0] if stair else 0.
  (active if status(r,None)=='abstain' else controls).append((cutoff,d,i))
  scores[status(r,stair[0][1] if stair else None)]+=1
  for k,(x,j) in enumerate(stair):
   events[x][status(r,j)]-=1
   events[x][status(r,stair[k+1][1] if k+1<len(stair) else None)]+=1
 intervals=[]
 best=0
 lo=0.
 for hi in sorted(events):
  if scores['wrong']==0 and scores['false']==0:
   best=max(best,scores['hit'])
   if scores['hit']==len(active):
    if intervals and intervals[-1][1]==lo:intervals[-1][1]=hi
    else:intervals.append([lo,hi])
  scores.update(events[hi])
  lo=hi
 assert scores['abstain']==len(active) and scores['quiet']==len(controls)
 return dict(active=len(active),controls=len(controls),weakest_active=min(active),strongest_control=max(controls),
             perfect_intervals=intervals,max_no_wrong_or_false=best,
             high=score(rows,1e-8),low=score(rows,1e-9))
out={}
for bits in (32,40):
 rows=[]
 out[bits]={}
 for d in (10,20,40):
  with open(f'{d}-400.bin','rb') as f:
   cases=[(d,i,staircase(samples(f.read(112*502*8)),bits)) for i in range(288)]
   assert not f.read()
  out[bits][d]=sweep(cases)
  rows.extend(cases)
 out[bits]['all']=sweep(rows)
 print(bits,out[bits],flush=True)
Path('cutoffs.json').write_text(json.dumps(out,indent=1))
