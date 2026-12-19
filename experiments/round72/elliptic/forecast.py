from foundation import *
from lattice import estimate, calc
from launch import speeds,ages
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
def trajectory(history,lam):
 # Unperturbed three-dimensional Gaussian has force (-1.3 + .1 log f²) f.
 # Derivative on the transverse harmonic adds +.2 and -.25 lambda.
 w=math.sqrt(1.3+.25*lam)
 a,b=cmath.exp(-.2j*w),1+0j
 samples=[]
 for r in history:
  samples.append(.004*b)
  a,b=b,2*b-a+.04*(-1.1-.25*lam+.1*math.log(max(1.e-100,r[4]**2)))*b
 return samples
def interp(z,j):
 assert 0<=j<=len(z)-1
 i=max(1,min(len(z)-3,int(j)));f=j-i
 return sum(z[i+k]*math.prod((f-u)/(k-u) for u in range(-1,3) if u!=k) for k in range(-1,3))
def track_slope(z):
 return slope(phase(list(map(cmath.phase,z))))
def forecasts():
 verify('protocol')
 prior=load('first_rest.txt')
 ctr=prior[4][0]
 z=trajectory(ctr,l2)
 w=track_slope(z[-601:])
 ratio=w/track_slope(trajectory(ctr,l1)[-601:])
 out=[]
 for s in speeds:
  for d in [0,1,2]:
   early=[list(map(float,line.split())) for line in Path(f'early{s}_{d}.txt').read_text().splitlines()]
   assert len(early)==251 and all(abs(i*.2-r[0])<1e-6 for i,r in enumerate(early))
   for age in ages:
    v=velocity([r[1:] for r in early[age-150:age+1]])
    p=math.sqrt(1-v*v/1.01)
    scales=dict(projected=predict(w,v,d,False)/w,kinematic=p,prior=predict(w,v,d,False,chi1)/w,static=1.)
    curves={k:[[q.real,q.imag] for q in [interp(z,(age+i)*scale) for i in range(601)]] for k,scale in scales.items()}
    neutral=stats(ctr[age:age+601],4)['rate']
    rates={}
    for R in [6,8]:
     tag=stats(prior[R][2],6)['rate']*ratio
     rates[str(R)]=dict(rest=[neutral,tag],projected=[estimate(neutral,v,d),predict(tag,v,d,False)],kinematic=[p*neutral,p*tag])
    out.append(dict(s=s,d=d,age=age,v=v,ratio=ratio,w=w,scales=scales,curves=curves,rates=rates))
 return (json.dumps(out,separators=(',',':'),allow_nan=False)+'\n').encode()
if __name__=='__main__':
 for s in speeds:
  for d in [0,1,2]:
   a=[Path(f'spatial{s}_{d}_{age}.txt').read_text().splitlines()[:age+1] for age in ages]
   b=[[f"{i*.2:.1f} "+" ".join(row.split()[1:3]) for i,row in enumerate(r)] for r in a]
   assert b[0]==b[1][:len(b[0])]
   Path(f'early{s}_{d}.txt').write_text("\n".join(b[1])+"\n")
 data=forecasts()
 with open('predictions.json','xb') as f:f.write(data)
 h=hashlib.sha256(data).hexdigest()
 Path('freeze.sha256').write_text(h+'  predictions.json\n'+''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p)+'\n' for p in sorted(Path('.').glob('spatial*.txt'))))
 print(h)
