from config import *
from array import array
reference=json.loads(Path('R260-2.json').read_text())
def test(key):
 n,d=pairs[key]
 T=280*d-1
 log=[tuple(map(int,l.split()[1:])) for l in Path(key+'.log').read_text().splitlines() if l.startswith('trial ')]
 assert log==trials(key)
 q=array('d');q.frombytes(Path(key+'.bin').read_bytes())
 if sys.byteorder!='little':q.byteswap()
 assert len(q)==2*T*20 and all(isfinite(x) for x in q)
 out={}
 time=40/dispersion(d,1)[1]
 for gate in (10,7,5):
  for m in (1,0):
   start=(1-m)*20*T
   t=[fsum(q[start+20*i+j] for i in range(T) if abs((i+1)*.2/d-time)<=gate) for j in range(10)]
   ref=reference[f'16/{gate}']['off']['flux']*(d/2)**3
   val=dict(sums=t,flux=t[0]/ref,normal=t[1]/ref,transverse=t[2]/ref,tilt=t[2]/t[1],abs_flux=fsum(abs(q[start+20*i]) for i in range(T) if abs((i+1)*.2/d-time)<=gate)/ref)
   out[f'{gate}/{m}']=val
   print(key,gate,m,*[f'{k}={v:.7g}' for k,v in val.items() if k!='sums'])
 assert abs(out['10/0']['flux'])<1.e-10 and abs(out['10/0']['transverse'])<1.e-10
 Path(key+'-audit.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':
 for key in sys.argv[1:] or pairs:test(key)
