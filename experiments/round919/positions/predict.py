from scipy.interpolate import CubicSpline
import numpy as np
c=.712768189823743
def slopes(y,d):
 g=CubicSpline(np.arange(len(y)),y)
 return np.array([np.polyfit(t,g(t),1)[0] for t in (2*d/c+np.arange(40,161),np.arange(720,901),np.arange(900,1073))])
def predict(d,h=1):
 a=np.load(f'path{d}_{h}.0_0.125.npz')['x']
 y=(a[0,1:]-a[1,1:]).sum(0)*1e6
 return slopes(y,d)
if __name__=='__main__':
 for d in [200,240,300]:
  for h in [2,1]:print(d,h,predict(d,h))
