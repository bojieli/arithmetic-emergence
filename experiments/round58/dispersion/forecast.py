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
def forecasts():
 verify('protocol')
 rest=load('rest300.txt')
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
     z=rest[R][j][-601:]
     predictions=[]
     for k in ([4] if j==0 else [4,6]):
      q=stats(z,k)
      w=q['rate']
      predictions.append(dict(rest=q,values=dict(contracted=estimate(w,v,d),kinematic=p*w,plane=calc(w,v,d,0),fixed=calc(w,v,d,.1),static=w)))
     cases.append(dict(R=R,j=j,pred=predictions))
   out.append(dict(nominal=s,axis=d,v=v,p=p,ticks=round(300*p),cases=cases))
 return (json.dumps(out,indent=2,allow_nan=False)+'\n').encode()
if __name__=='__main__':
 data=forecasts()
 name='predictions.json'
 with open(name,'xb') as f:f.write(data)
 h=hashlib.sha256(data).hexdigest()
 Path('freeze.sha256').write_text(h+'  '+name+'\n')
 print(h)
