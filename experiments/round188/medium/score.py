from pathlib import Path
from math import *
import json,sys
def load(tag,d):
 data=list(zip(*(tuple(map(float,k.split())) for k in Path(tag+'.dat').read_text().splitlines())))
 assert data[0]==tuple(range(300*d+1)) and all(isfinite(v) for c in data for v in c)
 return data[1:]
def dot(a,b):
 return fsum(x*y for x,y in zip(a,b,strict=True))
def diff(a,b):
 return [x-y for x,y in zip(a,b,strict=True)]
def study(d,kind='',gamma=.032):
 u,b,v,z,extra=load('clarge' if kind=='large' else f'c{d}',d)
 assert [u,b,v,z]==load('large' if kind=='large' else f'b{d}',d)
 step=.2/d
 j=max(range(len(u)),key=u.__getitem__)
 peak=step*(j+.5*(u[j-1]-u[j+1])/(u[j-1]-2*u[j]+u[j+1]))
 ids=range(ceil((peak-5)/step),floor((peak+5)/step)+1)
 ref=[u[k] for k in ids]
 grad=[(u[k+1]-u[k-1])/(2*step) for k in ids]
 mu=dot(grad,ref)/dot(ref,ref)
 a=[x-mu*y for x,y in zip(grad,ref)]
 def norm(q):return sqrt(dot(q,q)*step)
 def shift(q):return -dot(q,a)/dot(a,a)
 def score(q):
  s=shift(q)
  return dict(norm=norm(q),delay=s,relative_norm=norm(q)/norm(ref),time_fraction=abs(s)*norm(a)/norm(q))
 direct=[gamma**2*v[k] for k in ids]
 medium=[gamma**2*z[k] for k in ids]
 saturation=[gamma**2*extra[k] for k in ids]
 combined=[x+y for x,y in zip(medium,saturation)]
 total=[x+y for x,y in zip(direct,combined)]
 r=dict(peak=peak,amplitude=u[j],saturation=score(saturation),combined=score(combined),direct=score(direct),medium=score(medium),total=score(total))
 if d<=8 and kind!='large':
  tag=kind or f'e{d}'
  p,m,no=[load(tag+'-'+k,d)[0] for k in ('.0002','-.0002','0')]
  pair=[(p[k]-m[k])/.0004-u[k] for k in ids]
  single=[(p[k]-no[k])/.0002-u[k] for k in ids]
  r.update(exact=score(pair),positive=score(single),trace_error=norm(diff(pair,total))/norm(total),
      delay_error=abs(shift(diff(pair,total)))/(abs(shift(direct))+abs(shift(medium))+abs(shift(saturation))),
      background_error=max(abs(no[k]-gamma*b[k]) for k in ids)/max(abs(no[k]) for k in ids))
 print(kind,d,peak,*(round(r[x]['delay']*1e6,8) for x in ('direct','medium','saturation','combined','total','exact') if x in r),
       r.get('trace_error'),r.get('delay_error'))
 return r
if __name__=='__main__':
 if len(sys.argv)>1:
  for d in sys.argv[1:]:study(int(d))
 else:
  r={d:study(d) for d in (1,2,4,8,16)}
  r['large']=study(4,'large')
  r['half']=study(1,'half',.016)
  r['effects']={k:{q:dict(order=log2(abs(r[8][k][q]/r[16][k][q])),volume=r['large'][k][q]/r[4][k][q]-1)
                  for q in ('delay','norm')} for k in ('medium','saturation','combined','direct','total')}
  print(r['effects'])
  Path('corrected.json').write_text(json.dumps(r,indent=1))
