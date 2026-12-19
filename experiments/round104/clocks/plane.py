from forecast import *
import tempfile,subprocess,sys
def setups():
 out=[]
 for n in [160,320,640,1280,2560,5120]:
  inputs=[design(r,q) for q in (0,tau/n) for r in (1,2)]
  for scale in ([0,.04,-.04,.02,-.02] if n==5120 else [0,.04,-.04]):
   out.append(dict(i=len(out),n=n,scale=scale,j=scale*lam(tau/n),inputs=inputs))
 return out
def generate():
 with tempfile.TemporaryDirectory() as p:
  exe=p+'/plane'
  subprocess.run(['c++','-O3','-std=c++17','plane.cpp','-o',exe],check=True)
  for c in setups():
   f=Path("wave%d.txt"%c["i"])
   if f.is_file():continue
   data=[c['i'],c['n'],c['j']]
   for z in c['inputs']:data.extend([z['base'],z['q'],*z['previous']])
   q=subprocess.run([exe],input=' '.join(map(str,data))+'\n',text=True,capture_output=True,check=True)
   assert len(q.stdout.splitlines())==c['n']//32+1
   f.write_text(q.stdout)
   print(c['i'],c['n'],flush=True)
def read(c):
 rows=[list(map(float,t.split())) for t in Path('wave%d.txt'%c['i']).read_text().splitlines()]
 assert len(rows)==c['n']//32+1 and all(len(r)==19 and r[0]==c['i'] and r[1]==8*i and all(map(isfinite,r)) for i,r in enumerate(rows))
 z=[[complex(*s[j:j+2]) for s in rows] for j in [2,6,10,14]]
 return z,[s[-1] for s in rows]
def report():
 out=[];expect=rest()['ratio']
 for c in setups():
  fields,phi=read(c)
  if c['scale']==0:vac=fields;continue
  if c['scale']>0:plus=fields;pos=phi;continue
  avg=[(x-y)*.5 for x,y in zip(pos,phi)]
  integral=1.6*(sum(v*v for v in avg)-.5*(avg[0]**2+avg[-1]**2))
  for q,m in [(0,0),(tau/c['n'],2)]:
   obs=[]
   for j in (m,m+1):
    f=c['inputs'][j]['frequency']
    dp=[-cmath.phase(x/y) for x,y in zip(plus[j],vac[j])]
    dm=[-cmath.phase(x/y) for x,y in zip(fields[j],vac[j])]
    assert max(map(abs,dp+dm))<.1
    d=.5*(dp[-1]+dm[-1])
    obs.append(dict(frequency=f,phase=d,fractional=d/(f*integral),signed_peak=max(abs(x-y)*.5 for x,y in zip(dp,dm)),min_amplitude=min(map(abs,plus[j]+fields[j])),vacuum_error=max(abs(x-cmath.exp(-1j*i*1.6*f)) for i,x in enumerate(vac[j]))))
   R=obs[0]['fractional']/obs[1]['fractional']
   out.append(dict(n=c['n'],scale=abs(c['scale']),q=q,ratio=R,error=abs(R/expect-1),shared_minimax=match_error(R),components=obs,mean_bias=mean(avg),integral=integral))
 return dict(forecast=rest(),rows=out)
if __name__=='__main__':
 for line in Path('plane.sha256').read_text().splitlines():
  h,p=line.split();assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
 if '--generate' in sys.argv:generate()
 result=report()
 for r in result['rows']:print(r['n'],r['scale'],r['q'],r['ratio'],r['error'],r['mean_bias'])
 Path('plane.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
