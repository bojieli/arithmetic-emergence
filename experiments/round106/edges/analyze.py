"""Matched B-only finite-plate edge comparisons."""
from pathlib import Path
import sys,json
from collections import Counter
from statistics import median
source=Path('../../round105/horizon')
sys.path.insert(0,str(source.resolve()))
from gate import features
from run import unpack,bytes_per,detect,weights
def decode(u,phase):
 seq,delta=features(u)
 latch=next((k for k,v in enumerate(delta) if v>.001),None)
 low=detect(seq,1e-9)
 guarded=detect(seq[latch:],1e-9) if latch is not None else (None,None)
 if guarded[0] is not None:guarded=(guarded[0]+latch,guarded[1])
 hi=[]
 for k in range(240):
  v=u[k*502:k*502+500]
  hi.append(sum((round(x*16777216.)/16777216.)*w for x,w in zip(v,weights)))
 out=dict(peak=max(map(abs,seq)),flag=latch)
 for name,(t,c) in [('low',low),('guarded',guarded),('high',detect(hi,1e-8))]:
  out[name]=dict(code=c,lag=t-9-phase if t is not None else None)
 return out
def study(key):
 x,y=map(int,key.split('-'))
 assert (x==135)!=(y==155)
 dist=(min(y,155)+1-25) if x==135 else (min(x,135)+1-5)
 bound=8+(dist+4)//5
 logs=[list(map(int,line.split()[1:])) for line in Path(key+'.log').read_text().splitlines() if line.startswith('run ')]
 assert len(logs)==40
 rows=[]
 with open(key+'.bin','rb') as f, (source/'40-400.bin').open('rb') as base:
  for i,(ppm,phase,center,a,b,bad) in enumerate(logs):
   assert [ppm,phase,center,a,b]==[0,i//5,100,-1,i%5]
   u=unpack(f.read(bytes_per))
   base.seek((phase*36+b+1)*bytes_per)
   ref=unpack(base.read(bytes_per))
   first=next((k-7-phase for k in range(240) if u[k*502:k*502+500].tobytes()!=ref[k*502:k*502+500].tobytes()),None)
   assert first is None or first>=bound
   old=decode(ref,phase)
   assert old['low']=={'code':0,'lag':107}
   curr=decode(u,phase)
   rows.append(dict(b=b,phase=phase,bad=bad,first_B=first,baseline=old,current=curr))
  assert not f.read()
 first=[r['first_B'] for r in rows if r['first_B'] is not None]
 summary=dict(bound_B=bound,first_B=[min(first),max(first)] if first else None,bad=sum(r['bad']!=0 for r in rows),
    flagged=sum(r['current']['flag'] is not None for r in rows),
    peak=max(r['current']['peak'] for r in rows))
 for method in ['low','high','guarded']:
  group=[r['current'][method] for r in rows]
  lag=[v['lag'] for v in group if v['lag'] is not None]
  summary[method]=dict(codes=dict(Counter(str(v['code']) for v in group)),lags=[min(lag),median(lag),max(lag)] if lag else None,
      earlier_than_107=sum(t<107 for t in lag),later_or_quiet=sum(t>107 for t in lag)+40-len(lag))
 print(key,summary,flush=True)
 Path(key+'.json').write_text(json.dumps(dict(summary=summary,records=rows),indent=1))
for key in sys.argv[1:] or ['135-105','135-200','200-155','135-180']:study(key)
