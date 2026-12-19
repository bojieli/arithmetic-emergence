"""Replay R104, keeping the old detector independent of the timing and input labels."""
from array import array
from pathlib import Path
from cmath import exp
from math import pi,cos,tan
from statistics import median
import sys,json
rot=[exp(-2j*pi*i/5) for i in range(5)]
weights=[cos(2*pi*(i%5)/5)*rot[(i//50)%5]/500 for i in range(500)]
gate=tan(pi/20)
def decide(seq):
 previous=None
 for t,p in enumerate(seq):
  candidate=None
  for i,c in enumerate(rot):
   u=p*c
   if abs(u.real)>1e-8 and abs(u.imag)<gate*abs(u.real):
    candidate=i
    break
  if candidate is not None and previous==candidate:return t,candidate
  previous=candidate
 return None,None

def samples(record):
 u=array('d')
 u.frombytes(record)
 if sys.byteorder!='little':u.byteswap()
 return u

def read(d,side):
 phases=8 if side==400 else 1
 key=f'{d}-{side}'
 trials=[]
 alias=None
 logs=[list(map(int,l.split()[1:])) for l in Path(f'{key}.log').read_text().splitlines() if l.startswith('run ')]
 assert len(logs)==36*phases
 mixed={}
 if side==800:
  base=Path(f'{d}-400.bin').open('rb')
  alias=dict(pre=0,post=0,maxerror=0,first_after_B=None,changed_32=0,changed_verdict=0,changed_lag=0)
 with open(f'{key}.bin','rb') as f, open(f'../../round103/travel/{d}.bin','rb') as old:
  for i,(ppm,phase,center,a,b,flag) in enumerate(logs):
   assert [ppm,phase,center,a,b]==[0,i//36,100,i//6%6-1,i%6-1]
   record=f.read(112*502*8)
   assert record[:34*502*8]==old.read(34*502*8),('prefix',d,side,i)
   u=samples(record)
   assert len(u)==112*502
   if side==800:v=samples(base.read(112*502*8))
   raw=[];qseq=[];ref=[]
   for frame in range(112):
    start=frame*502
    row=u[start:start+500]
    q=[round(x*16777216.)/16777216. for x in row]
    raw.append(sum(x*w for x,w in zip(row,weights)))
    qseq.append(sum(x*w for x,w in zip(q,weights)))
    if side==800:
     other=v[start:start+500]
     rq=[round(x*16777216.)/16777216. for x in other]
     ref.append(sum(x*w for x,w in zip(rq,weights)))
     elapsed=frame-7-phase
     if row.tobytes()!=other.tobytes():
      if alias['first_after_B'] is None or alias['first_after_B']>elapsed:alias['first_after_B']=elapsed
      field='pre' if elapsed<44 else 'post'
      alias[field]+=sum(x!=y for x,y in zip(row,other))
      alias['maxerror']=max(alias['maxerror'],max(abs(x-y) for x,y in zip(row,other)))
      alias['changed_32']+=sum(x!=y for x,y in zip(q,rq))
   frame,code=decide(qseq)
   if side==800:
    t,c=decide(ref)
    alias['changed_verdict']+=c!=code
    alias['changed_lag']+=t!=frame
   lag=frame-9-phase if frame is not None else None
   active=min(a,b)>=0
   result=dict(phase=phase,a=a,b=b,first_bad_after_B=flag or None,active=active,lag=lag,code=code,correct=active and code==a*b%5,raw_peak=max(map(abs,raw)),rounded_peak=max(map(abs,qseq)))
   if active:
    contrast=[(ab-ob)-(ao-oo) for ab,ob,ao,oo in zip(raw,mixed[-1,b],mixed[a,-1],mixed[-1,-1])]
    peak=max(range(len(contrast)),key=lambda t:abs(contrast[t]))
    result.update(mixed_peak=abs(contrast[peak]),mixed_peak_lag=peak-9-phase)
   else:mixed[a,b]=raw
   trials.append(result)
  assert not f.read()
 if side==800:base.close()
 return trials,alias

def summarize(d,side,trials):
 active=[r for r in trials if r['active']]
 controls=[r for r in trials if not r['active']]
 def counts(limit):
  def detected(r):
   return r['code'] is not None and (r['lag']<=limit if limit!='old' else r['lag']<=24-r['phase'])
  return dict(hit=sum(detected(r) and r['correct'] for r in active),wrong=sum(detected(r) and not r['correct'] for r in active),false=sum(detected(r) for r in controls))
 lags=sorted(r['lag'] for r in active if r['correct'])
 peak=[r['mixed_peak'] for r in active]
 return dict(d=d,side=side,total=len(active),controls=len(controls),
  by_lag={k:counts(k) for k in ('old',16,32,48,64,80,95,102)},
  early=sum(r['lag'] is not None and r['lag']<d//5+2 for r in trials),
  bad=sum(r['first_bad_after_B'] is not None for r in trials),
  control_peaks={k:max(r[k] for r in controls) for k in ('raw_peak','rounded_peak')},
  min_median_max_mixed=[min(peak),median(peak),max(peak)],
  lag_range=[min(lags),max(lags)] if lags else None,median_detected=median(lags) if lags else None,
  half_all=lags[len(active)//2-1] if len(lags)>=len(active)//2 else None)

def main():
 keys=sys.argv[1:] or [f'{d}-{s}' for s in (400,800) for d in (10,20,40)]
 for key in keys:
  d,side=map(int,key.split('-'))
  trials,alias=read(d,side)
  summary=summarize(d,side,trials)
  print(summary,alias,flush=True)
  Path(f'{key}.json').write_text(json.dumps(dict(summary=summary,alias=alias,trials=trials),indent=1))
if __name__=='__main__':main()
