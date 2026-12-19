from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
c=.712768189823743;Q=.8879636367810232
exec(Path('score.py').read_text().split('for n,v in')[0])
for n in [769,770,771,775]:
 s=get(n,'iso')
 for d in range(200,321,20):
  p=get(n,'pair'+str(d))
  a=390+int((d-200)/20)*28
  if len(p)<=a+50 or len(s)<=a+50:continue
  sl=slice(a,a+51)
  x=np.arange(51)-25
  phi=p[sl,:,6];ref=s[sl,0,6]
  age=CubicSpline(s[:,0,6],s[:,0,0],extrapolate=False)(phi)
  assert np.all(np.isfinite(age))
  raw=1-(x@phi)/(x@ref);slow=1-(x@age)/(x@x)
  amp=(s[sl,:,7]-p[sl,:,7]).mean(0)
  print(n,d,'raw age scalar over cQ/D',np.round(np.array([raw.mean(),slow.mean(),amp.mean()])*d/(c*Q),6),'closure',p[a+50,0,3]-p[a+50,1,3])
