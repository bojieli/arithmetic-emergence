"""Approximate macroscopic prediction independent of the measured neutral and tangent fields."""
from cases import *
from statistics import fmean
from functools import lru_cache
c=sqrt(.04*(25+K))
def closed_strength(amp,width,high):
 omega,re,im,*cell=design(high)
 lam=K*(2-cell[1]-cell[4])
 if high:lam=12*(1+K)-lam
 now,prev=1.,complex(re,im)
 acc=0.
 for k in range(4):
  acc+=e[k]*abs(now)**2
  now,prev=(2+.04*(fp(k)-lam))*now-prev,now
 assert abs(now-complex(cos(.8*omega),-sin(.8*omega)))<1e-9
 return .001*lam*amp**2*fmean(x*x for x in cell)*pi**1.5*width**3*acc/(2*sum(x*x for x in e))
@lru_cache(None)
def phi(width,beta,r,t,count):
 dt=t/count
 total=0
 for i in range(count):
  tau=(i+.5)*dt
  pulse=c*(t-tau)
  w=width*sqrt(1+(beta*tau/width**2)**2)
  total+=(exp(-((r-pulse)/w)**2)-exp(-((r+pulse)/w)**2))/w
 return dt*total/(4*pi**1.5*c*r)
def rms(pairs):
 return sqrt(fmean((x/y-1)**2 for x,y in pairs))
def study(name):
 data=json.loads(Path(name+'.json').read_text())
 high=data['harmonic']<0
 s=data['width'];amp=data['amplitude'];beta=curvature(high)
 strength=closed_strength(amp,s,high)
 times=(544,576,600) if s==24 else (240,280,320)
 radii=(56,60,64) if s==24 else (24,28,32)
 outputs=[]
 for row in data['profiles']:
  if row['t'] not in times or row['r'] not in radii:continue
  r=row['r'];t=.2*(row['t']-3.5)
  item=dict(tick=row['t'],axis=row['axis'],r=r)
  for key in ('potential','inward'):
   vals=[]
   for count in (512,1024):
    def f(d):return strength*phi(s,beta,d,t,count)
    vals.append(f(r) if key=='potential' else (f(r-1)-f(r+1))*.5)
   point=strength/(4*pi*c*c*(r if key=='potential' else r*r-1))
   item[key]=dict(measured=row[key]['full'],predicted=vals[-1],point=point,quadrature=abs(vals[0]/vals[1]-1))
  outputs.append(item)
 assert len(outputs)==54
 summary={}
 for key in ('potential','inward'):
  values=[r[key] for r in outputs]
  summary[key]=dict(gaussian=rms([(q['measured'],q['predicted']) for q in values]),
      static=rms([(q['measured'],q['point']) for q in values]),
      max_quadrature=max(q['quadrature'] for q in values))
 print(name,strength,summary,flush=True)
 return dict(strength=strength,beta=beta,summary=summary,records=outputs)
if __name__=='__main__':
 paths=sys.argv[1:] or ['matched1300','matched1360','fixed1300','../../round109/localized/wide700','../../round110/branch/lower','../../round110/branch/equalE']
 for p in paths:
  Path(Path(p).name+'-gaussian.json').write_text(json.dumps(study(p),indent=1))
