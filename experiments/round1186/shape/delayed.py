"""Secondary phase diagnostics. Use actual path kinematics without fitting the phase."""
from predict import *
def score(r,K,folder):
 root=Path(f'../../round{r}/light/readings')
 tag='axial' if K==1 else 'heavy'
 names=[root/f'k{K}{n}.npz' for n in ['rest',tag]]
 if not names[0].exists():names[0]=Path(f"../../round1174/light/readings/k{K}rest.npz")
 if not names[1].exists():names[1]=Path(f"../../round1189/anisotropy/observed/{r}/readings/k{K}{tag}.npz")
 if not all(x.is_file() for x in names):return []
 a,b=map(np.load,names)
 rows=[]
 for mode in ['direct','causal']:
  n=7987 if mode=='causal' else 8001
  q=b[mode+'q'][:n];x=b[mode][:n];z=g*(x-v*t[:n])
  step=np.diff(x);D=1-step**2
  if min(D[2000:])<=0:continue
  # Early path failures do not contribute to the scored differences.
  clock=np.r_[0.,np.cumsum(np.sqrt(np.maximum(0,D)))]
  coord=g*(t[:n]-v*x)
  valid=min(abs(q[2000:]))>.05*abs(q[0]) and min(np.diff(phase(q)))>0 and min(D)>0
  base,F=init(K)
  y=F(phase(q))
  if not np.isfinite(y[2000:]).all():continue
  obs=scan(y,clock,1000)
  for key in dict.fromkeys(['rest',{1174:'phasevol',1182:'ratevol',1185:'rest',1187:'lowvol'}[r]]):
   P=phase(np.load(keyfile(K,key)))
   A=F(PchipInterpolator(t,P)(coord));delta=y-A
   w=scan(clock+delta,clock,1000)
   rows.append(dict(run=r,K=K,mode=mode,valid=valid,model=key,maxZ=max(abs(z)),worst=obs['worst'],residual=w['worst']))
 return rows
def keyfile(K,key):return f'{K}-{key}.npy'
if __name__=='__main__':
 rows=[]
 for r in [1174,1182,1185,1187]:
  for K in [1,2]:rows.extend(score(r,K,'light'))
 if rows:write('delayed',rows)
