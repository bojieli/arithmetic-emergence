import numpy as np
for path in ('mixed_neutral_400_0.05.npz','mixed_neutral_750_0.05.npz','mixed_neutral_400_0.025.npz'):
 d=np.load(path)
 for start in [200,400]:
  v=.5;k=v*v/(1-v*v)
  def slope(f):
   t=np.arange(start,2051)*f
   r=lambda name:np.polyfit(t,np.interp(t,np.arange(len(d[name])),d[name]),1)[0]
   return r('dz')/r('z')
  b=slope(1);a=slope(np.sqrt(1-v*v))
  print(path,start,a,b,((1+k/3)*a-b)/k)
