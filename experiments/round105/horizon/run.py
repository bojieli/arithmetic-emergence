"""Independent R105 replay. Compare the R104 prefix before evaluating the extended decision."""
import sys,json
from pathlib import Path
from statistics import median,fmean
from cmath import exp
from math import pi,cos,tan
from array import array
from contextlib import ExitStack
rot=[exp(-2j*pi*i/5) for i in range(5)]
weights=[cos(2*pi*(i%5)/5)*rot[(i//50)%5]/500 for i in range(500)]
gate=tan(pi/20)
methods=dict(primary=(32,1e-8),precision=(40,1e-8),sensitive=(40,1e-9))
frames=240
stride=502
bytes_per=8*frames*stride
def unpack(data):
 assert len(data)==bytes_per
 u=array('d')
 u.frombytes(data)
 if sys.byteorder!='little':u.byteswap()
 return u

def detect(seq,cut):
 prev=None
 for t,p in enumerate(seq):
  code=None
  for j,c in enumerate(rot):
   q=p*c
   if abs(q.real)>cut and abs(q.imag)<gate*abs(q.real):
    code=j
    break
  if code is not None and prev==code:return t,code
  prev=code
 return None,None

def assess(u):
 seq={32:[],40:[]}
 for t in range(frames):
  row=u[t*stride:t*stride+500]
  for bits in seq:
   scale=1<<(bits-8)
   seq[bits].append(sum((round(x*scale)/scale)*w for x,w in zip(row,weights)))
 return seq

def gradient(u,t,bits):
 scale=4*pi*1.01*400/.4
 assert t>=7
 error=abs(scale*fmean(u[stride*i+500]-u[stride*i+501] for i in range(t-7,t+1))-1)
 return error+scale*(2**(8-bits)+1e-10)
def analyze(d,side):
 key=f'{d}-{side}'
 logs=[list(map(int,l.split()[1:])) for l in Path(f'{key}.log').read_text().splitlines() if l.startswith('run ')]
 assert len(logs)==(288 if side==400 else 36)
 alias=None
 trials=[]
 with ExitStack() as stack:
  def opened(name):return stack.enter_context(open(name,'rb'))
  data=opened(key+'.bin')
  if d==40:prefix=opened('../../round104/window/'+key+'.bin')
  if side==800:
   base=opened('40-400.bin')
   alias=dict(first_B=None,max_error=0,n_different=0,changed={k:dict(verdict=0,time=0) for k in methods})
  for i,(ppm,phase,center,a,b,flag) in enumerate(logs):
   assert (ppm,phase,center,a,b)==(0,i//36,100,i//6%6-1,i%6-1)
   record=data.read(bytes_per)
   if d==40:
    assert record[:112*stride*8]==prefix.read(112*stride*8)
   u=unpack(record)
   active=min(a,b)>=0
   trial=dict(phase=phase,a=a,b=b,active=active,first_bad_B=flag or None)
   seq=assess(u)
   if side==800:
    v=unpack(base.read(bytes_per))
    original=assess(v)
    for t in range(frames):
     start=t*stride
     r=u[start:start+500]
     s=v[start:start+500]
     if r.tobytes()!=s.tobytes():
      elapsed=t-7-phase
      assert elapsed>=44+d//5
      if alias['first_B'] is None or alias['first_B']>elapsed:alias['first_B']=elapsed
      alias['max_error']=max(alias['max_error'],max(abs(x-y) for x,y in zip(r,s)))
      alias['n_different']+=sum(x!=y for x,y in zip(r,s))
   for method,(bits,cut) in methods.items():
    t,c=detect(seq[bits],cut)
    if side==800:
     t0,c0=detect(original[bits],cut)
     alias['changed'][method]['verdict']+=c0!=c
     alias['changed'][method]['time']+=t0!=t
    lag=t-9-phase if t is not None else None
    correct=active and c==a*b%5
    trial[method]=dict(code=c,lag=lag,correct=correct,
       peak=max(map(abs,seq[bits])),
       gradient_bound=gradient(u,t,bits) if correct else None)
   trials.append(trial)
  assert not data.read()
  if d==40:assert not prefix.read()
 return trials,alias
def summary(trials,d):
 active=[t for t in trials if t['active']]
 controls=[t for t in trials if not t['active']]
 out=dict(total=len(active),controls=len(controls),bad=sum(t['first_bad_B'] is not None for t in trials))
 for method in methods:
  def counts(limit):
   def detected(t):
    if t[method]['code'] is None:return False
    lag=t[method]['lag']
    return lag<=(102-t['phase'] if limit=='old' else limit)
   return dict(hits=sum(detected(t) and t[method]['correct'] for t in active),
        wrong=sum(detected(t) and not t[method]['correct'] for t in active),
        false=sum(detected(t) for t in controls))
  correct=[t[method] for t in active if t[method]['correct']]
  lags=sorted(t['lag'] for t in correct)
  out[method]=dict(by_lag={k:counts(k) for k in ('old',95,128,160,192,223,230)},
     early=sum(t[method]['lag'] is not None and t[method]['lag']<d//5+2 for t in trials),
     peak_control=max(t[method]['peak'] for t in controls),
     lag_range=[min(lags),max(lags)] if lags else None,
     median_detected=median(lags) if lags else None,
     half_all=lags[(len(active)-1)//2] if 2*len(lags)>=len(active) else None,
     worst_gradient_bound=max((t['gradient_bound'] for t in correct),default=None),
     joint=sum(t['gradient_bound']<.02 for t in correct))
 return out
if __name__=='__main__':
 for key in sys.argv[1:] or ('40-400','40-800','30-400'):
  d,side=map(int,key.split('-'))
  trials,alias=analyze(d,side)
  out=summary(trials,d)
  print(key,out,alias,flush=True)
  Path(key+'.json').write_text(json.dumps(dict(summary=out,alias=alias,trials=trials),indent=1))
