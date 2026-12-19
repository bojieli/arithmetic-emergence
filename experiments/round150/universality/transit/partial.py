from timing import *
from array import array
def partial(key):
 v=array('d');f=Path(key+'.bin')
 v.frombytes((f if f.exists() else f.with_suffix('.part')).read_bytes())
 if sys.byteorder!='little':v.byteswap()
 y={tuple(label):[u/e[k%4] for k,u in enumerate(v[301*i:301*i+301])] for i,label in enumerate(rows(key)[:len(v)//301])}
 def diff(d,m,a):
  return [(p-n)/(.0004*a) for p,n in zip(y[d,m,1,a],y[d,m,-1,a])]
 for d,m,s,a in y:
  if s!=-1 or not m:continue
  obs=timing(diff(d,m,a),diff(d,0,a),d)
  print(key,d,m,a,*(round(obs[k]*1.e6,5) for k in ('fit','peak_shift','fixed','normalized','relative_amplitude')))
if __name__=='__main__':
 for k in sys.argv[1:]:partial(k)
