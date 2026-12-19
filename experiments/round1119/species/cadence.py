from run import *
from scipy.interpolate import PchipInterpolator,CubicSpline
exec(Path('score.py').read_text().split('with open(\'scores.csv\'')[0])
def agetraces(s,dt,sub=1,method=PchipInterpolator):
 def trace(a):
  n=name(s,1,dt,a,600)
  z=np.fromfile('dense/'+n+'.bin','complex128')
  if len(z)!=80101:return None
  z=z[::sub]
  p=-np.unwrap(np.angle(z))
  assert np.min(np.diff(p))>0
  return p-p[0]
 def mass(a):
  e=np.loadtxt('dense/'+name(s,1,dt,a,600)+'.energy')
  return min(e[20:,2]/e[0,1])
 p,x,y=[trace(a) for a in (0,.001,-.001)]
 if any(z is None for z in [p,x,y]):return
 inv=method(p,np.arange(len(p))*sub/10,extrapolate=False)
 q=np.array([inv(z[::10//sub][:8001])-t for z in [x,y]])
 return np.stack([(q[0]-q[1])/2,q[0],q[1]]),min(mass(.001),mass(-.001))
if __name__=='__main__':
 print('s dt E100min age_final max_interpolation_change_ppm spline_vs_pchip_ppm worst_inc odd_diff_against_first plus minus finaldiff rel_t_5150_6190 residual-3000-4500')
 for d in [.1,.05,.025]:
  for s in ['first','second','scaled','mix1','mix2']:
   try:result=agetraces(s,d)
   except FileNotFoundError:continue
   if not result:continue
   q,r=result
   p,_=agetraces(s,d,10)
   cp,_=agetraces(s,d,method=CubicSpline)
   y=q-agetraces('first',d)[0]
   print(s,d,*['%.7g'%x for x in [r,q[0,-1],worst(q[0]-p[0])[0],worst(q[0]-cp[0])[0],worst(q[0]-pulse(600,.001))[0],*(worst(z)[0] for z in y),y[0,-1],1e6*(y[0,6190]-y[0,5150])/1040,1e6*(y[0,4500]-y[0,3000])/1500]])
  try:
   m=agetraces('mix2',d)[0]-agetraces('mix1',d)[0];print('mix contrast',d,worst(m[0]),'individual',worst(m[1]),worst(m[2]))
  except (FileNotFoundError,TypeError):pass
