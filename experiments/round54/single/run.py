from pathlib import Path
import json,itertools,math,functools,sys
# The first two steps use the same solver as the earlier study.
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'late'))
import importlib.util
spec=importlib.util.spec_from_file_location('waveops',Path(__file__).resolve().parents[1]/'late'/'operators.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
@functools.lru_cache(None)
def read(a,b,o,s,mode,amp):
 u={(o+a,0,0,s):amp}
 v=m.advance({},u,mode,0)
 for x in range(o-2,o+3):
  for k in range(5):v[x,b,3-abs(b),k]+=2**(k-4)
 w=m.advance(u,v,mode,1)
 # Full reached domain lies inside x=[-17,21], y,w=[-15,15].
 # Summing the last spatial Laplacian cancels each oriented pair.
 y=math.fsum(1.96*t+m.force(t) for t in w.values())-math.fsum(v.values())
 if o==s==0 and amp==1:
  chk=math.fsum(m.advance(v,w,mode,2).values())
  assert abs(y-chk)<1e-11
 return y
templates=[(read(0,b,0,s,'revised',1),s) for b in [0,1] for s in range(5)]
gap=min(abs(x-y) for x,s in templates for y,t in templates if s!=t)
def decode(y):return min((abs(x-y),s) for x,s in templates)[1]
out=dict(templates=templates,phase_gap=gap,tests=[])
for mode,amp in [('revised',1),('flat',1),('switch',1)]+[('revised',1+10.**(-i)) for i in [8,6,4,2]]:
 hits=nonzero=0;maxdev=0
 for a,b,o,s in itertools.product(range(-2,3),range(-2,3),range(5),range(5)):
  if a==o==0 and b in (0,1):continue
  y=read(a,b,o,s,mode,amp);ref=read(0,b,o,s,mode,amp)
  ok=(decode(y)-decode(ref)-a*b)%5==0
  hits+=ok;nonzero+=bool(a*b) and ok
  maxdev=max(maxdev,min(abs(x-y) for x,t in templates))
 out['tests'].append([mode,amp,hits,nonzero,maxdev])
print(out)
Path('results.json').write_text(json.dumps(out,indent=1))
