from measure import *
def speeds(grid):
 return np.array([stats(Path(f'{tag}_{grid}.npz'),36) for tag in ['weak','mixed','pure']])
raw=next(Path('../..').glob('round945/*/forecast.log'))
for grid in ['0.5_0.04_720','0.5_0.02_720','0.24_0.04_720']:
 v=speeds(grid)[:,[0,8]].T
 print(grid,'stress and energy')
 for eps,label in [(.004,'low'),(.008,'high')]:
  a=np.array([list(map(float,line.split(' rate vs point ℓ13 ')[1].split('[')[0].split())) for line in raw.read_text().splitlines() if line.startswith(label)])
  print(label,'relative reduction in spread',1-np.ptp(v,axis=1)/np.ptp(a[:,0]))
  print('rate errors ppm',a[:,1]-1e6*(np.sqrt(1-(eps*v)**2)-1))
for grid in ['0.5_0.04_720','0.5_0.02_720','0.5_0.0625_1120']:
 for tag in ['weak','mixed','pure']:
  f=np.load(f'{tag}_{grid}.npz')
  z=f['z'];r=np.arange(z.shape[1])*f['h'];R=36/c
  E,_,_,P,Q=CubicSpline(r,z*r[:,None]**2,axis=1).integrate(0,R).T[:5]
  _,j,_,_,_,J,F=CubicSpline(r,z,axis=1)(R).T[:7]
  lo,hi=(900,1072) if grid.endswith('1120') else (480,680)
  t=np.arange(445,445+len(E))
  def err(y,rhs):
   g=CubicSpline(t,rhs).antiderivative()
   return ((y[hi-445]-y[lo-445])-(g(hi)-g(lo)))/np.mean(E)/(hi-lo)
  print('mean balance errors',grid,tag,'E P Q',err(E,-R**2*j),err(P,-R**2*F),err(Q,P-R**3*J/3))
