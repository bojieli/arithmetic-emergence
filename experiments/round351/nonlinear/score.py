from config import *
from array import array
from math import isfinite,pi
import cmath
T=[[cmath.exp(-2j*pi*j*k/5) for k in range(5)] for j in (1,2)]
sets={'inner':[21,6],'outer':[16,11],'four':[16,21,6,11],'return':[0]}
def get(y):
 return tuple(sum(x*z for x,z in zip(y,v)) for v in T)
def score(d):
 forecasts=json.loads(Path('forecast.json').read_text())[d]
 vals=array('d');vals.frombytes(Path(d+'.bin').read_bytes())
 if sys.byteorder!='little':vals.byteswap()
 tags0=[line.split()[1:] for line in Path(d+'.log').read_text().splitlines() if line.startswith('start ')]
 assert tags0==[[k,f'{amp:.4f}',str(nl),str(mode)] for k,amp,nl,mode in plan()]
 assert len(vals)==3000*len(tags0) and all(isfinite(x) for x in vals)
 err=0.;data={}
 for j,(tag,a,nl,k) in enumerate(plan()):
  t=tags.index(tag);m=carriers.index(k)
  rows=[]
  for i in range(24):
   for x in range(25):
    q=3000*j+125*i+5*(x//5+5*(x%5))
    y=[v/a for v in vals[q:q+5]]
    if not nl:err=max(err,max(abs(u-v) for u,v in zip(y,forecasts[t][m][i//3][i%3][x])))
    rows.append(y)
  data[tag,k,a if nl else 0]=rows
 print(d,'linear',err,flush=True)
 assert err<1e-7
 out={}
 for k in carriers:
  for a in [0.,.01,-.01,.1,-.1,'p01','p1']:
   def sample(tag):
    if isinstance(a,str):
     amp=.01 if a=='p01' else .1
     return [[.5*(x+y) for x,y in zip(s,t)] for s,t in zip(data[tag,k,amp],data[tag,k,-amp])]
    return data[tag,k,a]
   ref=sample(tags[0]);C=[get(s) for s in ref]
   rows={}
   for tag in tags[1:]:
    y=sample(tag)
    v={}
    for label,idx in sets.items():
     q=[0.,0.,0.]
     for col in idx:
      for i in range(col,len(ref),25):
       z=get(y[i])
       q[0]=max(q[0],*(abs(u-b) for u,b in zip(z,C[i])))
       q[1]=max(q[1],*(abs(abs(u)-abs(b)) for u,b in zip(z,C[i])))
       q[2]=max(q[2],*(abs(u-b) for u,b in zip(sorted(ref[i]),sorted(y[i]))))
     v[label]=q
    rows[tag]=v
   out[f'{k}/{a}']=rows
   if a in (0.,.01,.1):print(k,a,*['%.7g'%min(v[s][i] for v in rows.values()) for s,i in [('return',0),('outer',1),('inner',2),('four',2)]],flush=True)
 Path(d+'.json').write_text(json.dumps(dict(linear=err,results=out)))
if __name__=='__main__':
 for d in sys.argv[1:] or ['8','16','32','64','128']:score(d)
