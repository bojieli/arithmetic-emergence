from foundation import *

import subprocess,tempfile,statistics,concurrent.futures
def read(name):
 data={}
 for line in Path(name+'.txt').read_text().splitlines():
  v=list(map(float,line.split()))
  assert len(v)==27 and all(map(math.isfinite,v))
  m,h,d,L,T,k,e,t=v[:8]
  rows=data.setdefault((int(m),int(h),k,int(L),v[24]),[])
  assert L in (160,640) and h*5==d and e==.01 and abs(.4*len(rows)-t)<1e-7
  rows.append(v[8:])
 assert len(data)==120 and all(len(x)==(101 if name=='early' else 601) for x in data.values())
 return data
def positions(x,L,j=0):
 return list(accumulate([math.remainder(b[j]-a[j],L) for a,b in zip(x,x[1:])],initial=x[0][j]))
def avg(x,j):return statistics.fmean(v[j] for v in x)
def params(data,mode):
 out=[]
 for (m,s,k,L,A0),x in data.items():
  if k==20:continue
  y=data[m,s,20,L,A0]
  c=math.sqrt(1+.01/s**2)
  w=slice(50,101) if mode=='early' else slice(None)
  v=fit(positions(x[w],L))
  p=math.sqrt(1-(v/c)**2)
  base=A0**2*(1.2-.2*math.log(A0))/1.2
  local=avg(x[w],13)/avg(y[w],13)*base
  total=avg(x[w],8)/avg(y[w],8)*base
  tail=avg(x[w],14)/avg(x[w],8)
  schemes={'early' if mode=='early' else 'full':(local*p,p)}
  if mode=='early':
   schemes.update(static=(local,1.),mass_only=(local*p,1.),speed_only=(1.,p),launch_amplitude=(base,p),total=(total*p,p))
  out.append(dict(cfg=[m,s,k,L,A0],velocity=v,p=p,local=local,total=total,tail=tail,schemes=schemes))
 return out
def oscillator(rows,n):
 jobs=sorted(set(tuple(t) for row in rows for t in row['schemes'].values()))
 with tempfile.TemporaryDirectory() as tmp:
  exe=str(Path(tmp)/'osc')
  subprocess.run(['c++','-O3','-ffp-contract=off','-std=c++17','predict.cpp','-o',exe],check=True)
  def integrate(job):
   rho,p=job
   A=1.
   for _ in range(10):A-=(A*A*(1.2-.2*math.log(A))-1.2*rho)/(A*(2.2-.4*math.log(A)))
   case=' '.join(map(str,[n,0,A,rho]+[i*.4*p for i in range(601)]))
   raw=[list(map(float,x.split())) for x in subprocess.check_output([exe],input=case,text=True).splitlines()]
   alpha=[math.atan2(math.sin(x)/p,math.cos(x)) for x,y in raw]
   return [phase(alpha),phase([y for x,y in raw])]
  with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
   return dict(zip(jobs,pool.map(integrate,jobs)))
def forecast(mode,n):
 data=read(mode)
 rows=params(data,mode)
 model=oscillator(rows,n)
 for r in rows:
  x=data[tuple(r['cfg'])]
  ph=[phase([z[j] for z in x[:101]]) for j in (4,5)]
  r['predictions']={}
  for name,args in r['schemes'].items():
   r['predictions'][name]=model[args]
  if mode=='early':
   r['predictions']['extrapolate']=[[.4*i*fit(y[50:]) for i in range(601)] for y in ph]
  for name,curves in r['predictions'].items():
   adjusted=[]
   for curve,obs in zip(curves,ph):
    offset=statistics.fmean(obs[j]-curve[j] for j in range(50,101))
    adjusted.append([z+offset for z in curve[150:]])
   r['predictions'][name]=adjusted
 return rows
if __name__=='__main__':
 verify('protocol')
 name='frozen.json'
 data=(json.dumps(forecast('early',512),separators=(',',':'),allow_nan=False)+'\n').encode()
 with open(name,'xb') as f:f.write(data)
 digest=hashlib.sha256(data).hexdigest()
 Path('frozen.sha256').write_text(digest+'  '+name+'\n')
 print(digest)
