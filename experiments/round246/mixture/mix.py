from run import *
from itertools import product
def medium(r,d,speed,frac):
 q=coeff(r,1/d,speed,frac)
 k=k0/d**2;h=1+k0-k;t=q['q'];b=trans(r)[0]
 L=k*(b+4*sin(.5*t)**2)+4*h*sin(2.5*t)**2
 E=k*(b+4*(.8*sin(.5*t)**2+.2*sin(2*t)**2))
 return q,L/E,4*k/(k+25*h)
def solve(row):
 r,d,speed,frac=row
 q,ratio,gap=medium(*row)
 z=coeff(r,1/d,0,frac)
 def compute(law,ref,mesh):
  a=z if ref else q
  gamma=1. if ref else 1.+law*(ratio-1.)
  return (a['beta']*gamma**8,a['delta'],*mesh)
 def sample(laws,mesh):
  records=[compute(0,True,mesh)]+[compute(w,False,mesh) for w in laws]
  v=''.join('%s %s %s %s\n'%t for t in records)
  records=[list(map(float,s.split())) for s in subprocess.check_output([exe],input=v,text=True).splitlines()]
  assert len(records)==len(laws)+1
  for a in records:assert abs(a[1]-1)<1.e-7 and a[-1]<1.e-8 and a[0]<0
  base=records[0][0]*z['Dperp']/z['R']**2
  out=[]
  for w,a in zip(laws,records[1:]):
   rho=1+w*(ratio-1)
   D=q['boost']*a[0]*q['Dperp']*rho**4/q['R']**2/base
   out.append(dict(law=w,rho=rho,rate=D,peak=q['fieldscale']*rho**3*a[4],gapless=w+(1-w)*gap,
      mass_error=abs(a[1]-1),predicted=(1+w*(q['boost']**2-1))**4))
  return out
 laws=(0,.0001,.0005,.001,.002,.005,.01,.02,.05,.1)
 scan=sample(laws,(.01,4))
 assert all(a['rate']<b['rate'] for a,b in zip(scan,scan[1:]))
 assert abs(scan[0]['rate']-1)<.01 and scan[-1]['rate']>1.01
 old=next((v for v in base_data if (v['r'],v['eps'],v['speed'],v['fraction'])==(r,1/d,speed,frac)),None)
 check=abs(scan[0]['rate']/old['dilation_ratio']-1) if old else None
 if old:assert check<1.e-7
 def bisect(mesh):
  lo=0.;hi=.1
  for _ in range(22):
   mid=(lo+hi)/2
   if sample([mid],mesh)[0]['rate']>1.01:hi=mid
   else:lo=mid
  return [lo,hi]
 def checkmesh(mesh):
  # linearized endpoint comparison, one Newton correction around the fine bracket.
  a,b=sample([lo-.00001,hi+.00001],mesh)
  return a['law']+(1.01-a['rate'])*(b['law']-a['law'])/(b['rate']-a['rate'])
 lo,hi=bisect((.01,4))
 coarse=checkmesh((.02,4));angular=checkmesh((.02,3))
 x=dict(r=r,d=d,speed=speed,action=frac,ratio=ratio,gap=gap,threshold=[lo,hi],max_gap=hi+(1-hi)*gap,
    reference=check,scan=scan,peak=max(w['peak'] for w in scan),coarse=coarse,angular=angular,
    dilute=(1.01**.25-1)/(q['boost']**2-1))
 print(row,lo,x['max_gap'],x['peak'],check,flush=True)
 return x
if __name__=='__main__':
 base_data=json.loads(Path('baseline.json').read_text())
 with tempfile.TemporaryDirectory() as tmp:
  exe=Path(tmp)/'axis'
  subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','axis.cpp','-o',exe],check=True)
  with ThreadPoolExecutor(3) as pool:rows=list(pool.map(solve,product([1,2],[8,32,64],[.68,.9],[1.,.25])))
 Path('measured.json').write_text(json.dumps(rows,indent=1))
