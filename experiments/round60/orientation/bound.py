"""Upper bound on nonnegative combinations of frozen doubled-angle estimates."""
from pathlib import Path
import cmath,math,json
def test(data):
 out=[]
 for axis in data:
  if axis['m']!=300:continue
  for name,keys in [('strips',['X','W','plus','minus']),('broad',['X','W','plus','minus','original','radial','point'])]:
   rows=[]
   for r in axis['rows']:
    if r['blank']:continue
    t=cmath.exp(-2j*math.tau*r['a']*r['b']/5)
    z=[t*complex(*r['readers'][k]['Q']) for k in keys]
    if min(map(abs,z))<=1e-24:continue
    for sign in (-1,1):
     slacks=[(math.sin(math.pi/5)*q.real+sign*math.cos(math.pi/5)*q.imag)/abs(q) for q in z]
     if max(slacks)<-1e-6:
      assert all(not r['readers'][k]['correct'] for k in keys)
      rows.append(dict(a=r['a'],b=r['b'],time=r['time'],sign=sign,upper=max(slacks),slacks=slacks,min_abs=min(map(abs,z))))
      break
   result=dict(axis=axis['axis'],group=name,keys=keys,n=len(rows),cases=rows)
   out.append(result)
   print(result['axis'],name,len(rows),min(rows,key=lambda x:x['upper'],default=None))
 if len(data)==4:Path('bound.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':test(json.loads(Path('results.json').read_text()))
