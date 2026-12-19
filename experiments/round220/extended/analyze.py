from config import *
from cell import forecast,cell
from array import array
def read(key):
 n,d=settings[key];steps=20*d
 order=[tuple(map(int,k.split()[1:])) for k in Path(key+'.log').read_text().splitlines() if k.startswith('trial ')]
 assert order==records(key)
 a=array('d');a.frombytes(Path(key+'.bin').read_bytes())
 if sys.byteorder!='little':a.byteswap()
 assert len(a)==len(order)*8*(steps+1) and all(map(isfinite,a))
 def get(mode,r,j,m):
  i=order.index((mode,r))*8*(steps+1)+2*j+m
  return a[i:i+8*(steps+1):8]
 out={}
 for j,w in enumerate((0,12,24,36)):
  means=get(1,1,j,1)
  assert all(means==get(m,r,j,1) for m,r in order if m)
  assert max(abs(x) for r in (1,2) for x in get(0,r,j,1))==0
  err=max(abs(x-y) for r in (1,2) for x,y in zip(get(0,r,j,0),cell(d,r,0.)))
  mask=max(abs(x-y) for r in (1,2) for x,y in zip(get(1,r,j,0),get(2,r,j,0))) if (2,1) in order else None
  assert err<1.e-10 and (mask==None or mask<1.e-10)
  def D(m):return get(m,1,j,0)[-1]-get(m,2,j,0)[-1]
  delta=D(1)-D(0)
  pred=delta/forecast(d)['slope']
  z=[soft[t%4]**2 for t in range(steps)]
  target=fsum(x*y for x,y in zip(z,means))/fsum(z)
  obs=sqrt(1-2*pred)-1
  rms=sqrt(1-2*target)-1
  out[w]=dict(active=D(1),vacuum=D(0),signal=delta,cell=err,mask=mask,
    estimated=pred,target=target,initial=means[0],final=means[-1],minimum=min(means),maximum=max(means),
    estimate_rms=obs,target_rms=rms,rel=abs(pred/target-1),noise=abs(delta)*sqrt(5)/(20*sqrt(2)))
  print(key,w,'p',target,'estimate',pred,'relative',out[w]['rel'],'sigma',out[w]['noise'])
 Path(key+'.json').write_text(json.dumps(out,indent=1))
 return out
if __name__=='__main__':
 allrows=[v for tag in sys.argv[1:] or settings for v in read(tag).values()]
 if len(allrows)==12:
  print(sum(v['rel']<.10 for v in allrows),min(v['noise'] for v in allrows),max(v['cell'] for v in allrows))
