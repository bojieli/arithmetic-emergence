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
original=run
assert src.count('velocity(q)/m')==1
def smooth(q):
 u=np.arange(-8,9)/8
 X=np.vander(u,11,increasing=True)
 coeff=np.linalg.pinv(X)[1]/4
 assert np.max(abs(coeff@X-np.eye(11)[1]/4))<1e-12
 return np.lib.stride_tricks.sliding_window_view(q,17,axis=0)@coeff
altered=src.replace('velocity(q)/m','smooth(q)/m').replace('def observe(','def filtered(').replace('def run(','def trial(').replace('result=observe_perm(trace,h,perm)','current.append(perm);result=filtered(trace,h)')
exec(altered)
def test(name):
 global limit,current,diagnostic
 old=json.loads(Path(name).read_text())
 output=[]
 limit=9601
 for method,reader in [("baseline",original),("filtered",trial)]:
  current=[];diagnostic=[]
  new=reader(str(Path(name).with_suffix('.raw')))
  assert new['sha256']==old['sha256'] and len(diagnostic)==10
  for i,(r,b) in enumerate(zip(new['rows'],old['rows'])):
   if r['stop']!=30000:continue
   ok,exact,gap=diagnostic[i//4]
   assert not r['accepted'] or (ok and exact==r['exact'])
   data={k:r[k] for k in ['h','dt','noise','seed','component','eps','accepted','inferred','readout','timing','physical','combined','error']}
   output.append(dict(data,method=method,window=(limit-1)//2,graphOK=ok,graphExact=exact,gap=gap))
 return old['sha256'],output
print(json.dumps({n:test(n) for n in names},allow_nan=False))
