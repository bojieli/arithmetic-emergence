import sys
sys.path.insert(0,'../../round908/dipole')
import importlib.util
spec=importlib.util.spec_from_file_location('point','../../round908/dipole/score.py')
point=importlib.util.module_from_spec(spec);spec.loader.exec_module(point)
from predict import np,c,CubicSpline
obs=list(point.residuals())
errors=[]
for d,v in obs:
 x=np.load(f'forecast_mixed_{d}_1.0_0.125.npz')['x']
 u=np.arange(40,161)+2*d/c
 g=CubicSpline(np.arange(1081),1e6*(x[0,0]-x[1,0]))
 y=np.polyfit(u,g(u),1)[0]
 print(d,'full residual',v[1],'forecast',y,'remaining',v[1]-y)
 errors.append([v[1],v[1]-y])
if len(errors)==3:
 a,b=np.mean(np.array(errors)**2,axis=0)**.5
 print('RMS before after',a,b,'pass',b<=a/2 and abs(np.array(errors)[:,1]).max()<=3)
