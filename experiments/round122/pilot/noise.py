from run import *
from math import asin
import random
eta=1e-11
threshold=2*eta
def hold():
 for d in [16,64]:
  for a in range(-1,5):
   for b in range(-1,5):
    yield (a,b,d,.001,.001,0,0,0,16*d)
    if min(a,b)>=0:yield (a,b,d,0,.001,0,0,0,16*d)
def score():
 if '--fresh' in sys.argv:
  with tempfile.TemporaryDirectory() as t:
   exe=build(t)
   raw=execute(exe,(0,1),list(hold()))
   if sys.byteorder!='little':raw.byteswap()
   Path('noise.bin').write_bytes(raw.tobytes())
 raw=array('d',Path('noise.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 assert len(raw)==130*len(list(hold()))
 rows=[]
 rng=random.Random(501203)
 for j,(a,b,d,g,p,ph,ox,ow,t) in enumerate(hold()):
  target=None if min(a,b)<0 or not g else a*b%5
  v=raw[130*j+53:130*j+78]
  peak=raw[130*j+104]
  x,y,r=measure(v)
  least=min(abs(x),abs(y),abs(r))
  bound=None
  if target is None:cert=least+eta<=threshold
  else:
   residual=abs(cmath.phase((y*x.conjugate())**4*(r.conjugate())**2*cmath.exp(-8j*target*delta)))
   if least>eta:bound=residual+sum(mult*asin(eta/abs(z)) for mult,z in [(4,x),(4,y),(2,r)])
   cert=least>threshold+eta and bound<pi/5
  ok=0
  for i in range(5):
   for k in range(5):
    noisy=[val+rng.choice([-eta,eta]) for val in shift(v,i,k)]
    ok+=decode(measure(noisy),threshold)==target
  rows.append(dict(a=a,b=b,d=d,g=g,target=target,peak=peak,least=least,cert=cert,angles=bound,ok=ok))
 print(len(rows),sum(r['cert'] for r in rows),sum(r['ok'] for r in rows),max(r['peak'] for r in rows))
 print('minimum active coefficient',min(r['least'] for r in rows if r['target']!=None),'worst phase bound',max(r['angles'] or 0 for r in rows))
 print('worst control minimum',max(r['least'] for r in rows if r['target']==None))
 Path('noise.json').write_text(json.dumps(rows,allow_nan=False,separators=(',',':'))+'\n')
if __name__=='__main__':score()
