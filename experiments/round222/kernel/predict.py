from kernel import *
from array import array
def run(key):
 n,d=settings[key]
 q=json.loads(Path('kernels.json').read_text())[str(d)]
 obs=json.loads(Path(key+'.json').read_text())
 a=array('d');a.frombytes(Path(key+'.bin').read_bytes())
 if sys.byteorder!='little':a.byteswap()
 assert records(key)[0]==(1,1)
 T=20*d
 out={}
 for j,w in enumerate((0,12,24,36)):
  p=a[2*j+1:T*8:8]
  v=obs[str(w)]
  x=v['signal']
  core=dot(q['g'],p)
  static=q['slope']*dot(q['a'],p)
  full=signal(d,p)-signal(d,[0.]*T)
  out[w]=dict(core=core,static=static,full=full,actual=x,err=abs(core/x-1),static_err=abs(static/x-1),nonlinear=abs(full/core-1))
  print(key,w,out[w])
 return out
if __name__=='__main__':
 q={k:run(k) for k in settings}
 rows=[v for r in q.values() for v in r.values()]
 print('count',sum(v['err']<.10 for v in rows))
 for k in ('err','static_err','nonlinear'):print(k,sqrt(fsum(v[k]**2 for v in rows)/len(rows)),max(v[k] for v in rows))
 Path('comparison.json').write_text(json.dumps(q,indent=1))
