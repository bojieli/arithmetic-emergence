import gzip,json,math,cmath
from pathlib import Path
def load(key):
 rows=gzip.decompress(Path(key+'.gz').read_bytes()).decode().splitlines()
 return json.loads(rows[0]),[list(map(float,r.split())) for r in rows[1:]]
def rms(v):return math.sqrt(math.fsum(x*x for x in v)/len(v))
def spec(v,hz):
 z=cmath.exp(-2j*hz);w=[math.sin(math.pi*i/(len(v)-1))**4 for i in range(len(v))]
 m=math.fsum(x*t for x,t in zip(v,w))/sum(w)
 return 2*sum(t*(x-m)*z**i for i,(x,t) in enumerate(zip(v,w)))/sum(w)
def peak(v,guess):
 l,r=guess-.002,guess+.002
 for _ in range(26):
  a=(2*l+r)/3;b=(l+2*r)/3
  if abs(spec(v,a))>abs(spec(v,b)):r=b
  else:l=a
 return .5*(l+r)
def calc(key):
 args,rows=load(key)
 for row in rows:
  for i in range(4):row[4+9*i]+=.5*args[3]*(row[1]+.5*row[2]**2)
 N=args[1]
 v=[r[-2]for r in rows]
 early=v[300:1201];late=v[1500:2401];ww=peak(v[300:],.033)
 out=dict(freq=ww,mu=rows[0][-1],core=[abs(spec(vv,ww))for vv in [early,late]],det=[])
 for j,D in enumerate([100,200,400,800]):
  s=3+9*j
  def diff(t,u,i):return rows[u//2][s+i]-rows[t//2][s+i]
  drift=max(abs(sum(diff(0,t,i)for i in (1,2,3)))for t in range(0,4801,2))
  dm=max(abs(diff(0,t,0)+diff(0,t,4))for t in range(0,4801,2))
  P=[r[s+7]for r in rows[(D+1000)//2:(D+4000)//2+1]]
  amps=[abs(spec(P,i*ww))for i in range(1,5)]
  late=[[diff(t,u,i)for i in [2,3,4]]for t,u in [(0,1600),(1600,3200),(3200,4800),(1600,4800)]]
  out['det'].append(dict(D=D,energy_error=drift,action_error=dm,rms_velocity=rms(P),amps=amps,flux=late))
 return out
if __name__=='__main__':
 o={}
 for p in sorted(Path('.').glob('*.gz')):
  if p.stem.startswith('F'):continue
  z=calc(p.stem);o[p.stem]=z
  print(p.stem,'freq mu core ratio',*['%.7g'%x for x in [z['freq'],z['mu'],*z['core'],z['core'][1]/z['core'][0]]])
  for d in z['det']:
   print(d['D'],*['%.4g'%x for x in [d['energy_error'],d['action_error'],*d['amps'],*d['flux'][0],*d['flux'][-1]]])
 Path('results.json').write_text(json.dumps(o,indent=2))
