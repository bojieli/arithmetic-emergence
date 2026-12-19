from pathlib import Path
import json,hashlib
src=Path('analyze.py').read_text().split('print(json.dumps(run(')[0]
assert src.count('solve(trace[:2401],h)')==1
src=src.replace('solve(trace[:2401],h)','checksolve(trace[:limit],h)')
exec(src)
def checksolve(trace,h):
 result=solve(trace,h)
 graph=result[0]
 perm=current[-1]
 diagnostic.append((bool(result[3]),bool(np.array_equal(graph,truth[np.ix_(perm,perm)])),float(result[4])))
 return result
def observe_perm(trace,h,perm):
 current.append(perm)
 return observe(trace,h)
src=src.replace('result=observe(trace,h)','result=observe_perm(trace,h,perm)')
exec(src)
def test(name):
 global limit,current,diagnostic
 old=json.loads(Path(name).read_text())
 output=[]
 for limit in [2401,9601]:
  current=[];diagnostic=[]
  new=run(str(Path(name).with_suffix('.raw')))
  assert new['sha256']==old['sha256'] and len(diagnostic)==10
  for i,(r,b) in enumerate(zip(new['rows'],old['rows'])):
   if limit==2401:
    for k,v in b.items():
     if isinstance(v,float):assert abs(r[k]-v)<1e-7
     else:assert r[k]==v
   if r['stop']!=30000:continue
   ok,exact,gap=diagnostic[i//4]
   assert not r['accepted'] or (ok and exact==r['exact'])
   data={k:r[k] for k in ['h','dt','noise','seed','component','eps','accepted','inferred','readout','timing','physical','combined','error']}
   output.append(dict(data,window=(limit-1)//2,graphOK=ok,graphExact=exact,gap=gap))
 return old['sha256'],output
print(json.dumps({n:test(n) for n in names},allow_nan=False))
