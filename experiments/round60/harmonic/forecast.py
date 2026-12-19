from foundation import *
from lattice import estimate, calc
from launch import speeds
import cmath
radii=[4,5,6,8,10]
def load(path,epoch=300):
 data={r:[[] for _ in range(4)] for r in radii}
 for line in Path(path).read_text().splitlines():
  vals=list(map(float,line.split()))
  assert len(vals)==13 and all(map(math.isfinite,vals))
  R,d,v,j,t=vals[:5]
  z=data[int(R)][int(j)]
  assert abs(t-.2*(len(z)-(epoch if j<2 else 0)))<1e-6
  z.append(vals[5:])
 assert all(list(map(len,x))==[epoch+601,epoch+601,601,601] for x in data.values())
 return data
def slope(x):return 2*fit(x)
def position(x,j):
 return list(accumulate([math.remainder(b[j]-a[j],100) for a,b in zip(x,x[1:])],initial=x[0][j]))
def velocity(x):
 return math.hypot(*(slope(position(x,j)) for j in (0,1)))
def signal(x,j):
 return [complex(*z[j:j+2]) for z in x]
def stats(x,j):
 y=signal(x,j)
 angle=phase(list(map(cmath.phase,y)))
 return dict(rate=slope(angle),min_amp=min(map(abs,y)),max_step=max(abs(a-b) for a,b in zip(angle,angle[1:])),turns=angle[-1]/math.tau)
from band import predict,corr
l1,l2=1.0335520108566278,(5-math.sqrt(5))/2
chi1=.741611997285843
def tangent(history,lam):
 # Unperturbed three-dimensional Gaussian has force (-1.3 + .1 log f²) f.
 # Derivative on the transverse harmonic adds +.2 and -.25 lambda.
 w=math.sqrt(1.3+.25*lam)
 a,b=cmath.exp(-.2j*w),1+0j
 samples=[]
 for r in history:
  samples.append(cmath.phase(b))
  a,b=b,2*b-a+.04*(-1.1-.25*lam+.1*math.log(max(1.e-100,r[4]**2)))*b
 return slope(phase(samples[-601:]))
def forecasts():
 verify('protocol')
 assert abs(corr-(3+math.sqrt(5))/8)<1e-12
 prior=load('first_rest.txt')
 rest=load('rest300.txt')
 assert all(x[:6]==y[:6] and max(abs(x[i]-y[i]) for i in (6,7))<1e-14 for x,y in zip(prior[4][0],rest[4][0]))
 ratio=tangent(prior[4][0],l2)/tangent(prior[4][0],l1)
 out=[]
 for s in speeds:
  for d in [0,1,2]:
   early=[list(map(float,line.split())) for line in Path(f'early{s}_{d}.txt').read_text().splitlines()]
   assert len(early)==301 and all(abs(i*.2-z[0])<1e-6 for i,z in enumerate(early))
   v=velocity([z[1:] for z in early[100:]])
   p=math.sqrt(1-v*v/1.01)
   cases=[]
   for R in radii:
    for j in range(4):
     if j<2 and R!=4:continue
     pred=[]
     for k in ([4] if j==0 else [4,6]):
      b=stats(prior[R][j][-601:],k)['rate']
      q=stats(rest[R][j][-601:],k)
      w=q['rate'];scalar=estimate(w,v,d)
      vals=dict(projected=scalar,prior_overlap=scalar,scalar=scalar,band=scalar,kinematic=p*w,static=w,shift=estimate(b,v,d),tangent=estimate(b,v,d))
      if k==6:
       vals.update(projected=predict(w,v,d,False),prior_overlap=predict(w,v,d,False,chi1),band=predict(w,v,d,True),
                   shift=predict(math.sqrt(b*b+.25*(l2-l1)),v,d,False),tangent=predict(b*ratio,v,d,False))
      pred.append(dict(rest=q,previous_rate=b,values=vals))
     cases.append(dict(R=R,j=j,pred=pred))
   out.append(dict(nominal=s,axis=d,v=v,p=p,ratio=ratio,cases=cases))
 return (json.dumps(out,indent=2,allow_nan=False)+'\n').encode()
if __name__=='__main__':
 data=forecasts()
 name='predictions.json'
 with open(name,'xb') as f:f.write(data)
 h=hashlib.sha256(data).hexdigest()
 Path('freeze.sha256').write_text(h+'  '+name+'\n')
 print(h)
