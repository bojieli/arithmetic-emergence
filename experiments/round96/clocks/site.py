from compare import *
def sites():
 for i in range(4):
  yield dict(settings()[i%2],index=i+30,name='site',target=.52,bx=56,width=9.5,strength=6,amp=.075 if i<2 else .015)
def acquire():
 verify()
 code=launch.remote
 for s in sites():
  launch.remote=code.replace(Path('force.cu').read_text(),Path('site.cu').read_text())
  c,attempts,_=get(s,True)
  launch.remote=code.replace(Path('force.cu').read_text(),Path('site_taylor.cu').read_text())
  launch.run(dict(c,i=c['index']+500,j=c['strength']))
def analyze(s):
 c,attempts,data=get(s)
 model=derivative(c)
 def theta(x):
  a,b=x
  return [p*p*q.conjugate() for p,q in zip(a['thin'],b['thin'])]
 u,v,w=map(theta,data)
 ray=phase(u)
 def residual(z):return [-cmath.phase(x/y) for x,y in zip(z,u)]
 p,q=residual(v),residual(w)
 f=avg(p,q);o=contrast(p,q)
 m=model['clock']['thin']['fixed']
 a=score_one(s)
 assert max(abs(x-y) for x,y in zip(a['clock']['thin']['phase'],f))<1.e-14
 return dict(case=c,attempts=attempts,matched=a['matched'],vacuum=ray,nu=slope(ray),even=f,odd=o,prediction=m,predicted_odd=model['clock']['thin']['odd'],broad=a['clock']['wide']['fixed'],min_signal=min(abs(z/t['thin'][0]) for g in data for t in g for z in t['thin']),single_end=f[-1],odd_peak=max(map(abs,o)),predicted_end=m[-1],raw_step=max(abs(x-y) for x,y in zip(ray,ray[1:])),trace=error(m,f))
if __name__=='__main__':
 for line in Path('site.sha256').read_text().splitlines():
  h,p=line.split();assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
 if '--generate' in sys.argv:acquire()
 rows=[analyze(s) for s in sites()]
 checks=error([r['predicted_end'] for r in rows],[r['single_end'] for r in rows])
 for r in rows:print(r['case']['pair'],r['matched'],r['nu'],r['single_end'],r['predicted_end'],r['broad'],r['odd_peak'],r['min_signal'])
 print(checks)
 Path('site.json').write_text(json.dumps(dict(rows=rows,checks=checks),indent=2,allow_nan=False)+'\n')
