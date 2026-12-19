import sys
sys.path.insert(0,'../../round903/feedback')
from score import *
def field(r):
 x=np.load(f'{r}forecast_mixed_200_1.0_0.125.npz')['x']
 return 1e6*(x[1,0,:721]-x[0,0,:721])
a=field(-10)
for j in [1,0,2,3]:
 E=[]
 for r in [24,48,80]:
  folder='904/control' if r==24 else '903/feedback'
  try:y=gap(f'../../round{folder}/{r}',j)-gap(0,j)
  except FileNotFoundError:continue
  for lo in [480,600]:
   v,p,q=[rate(u,lo) for u in [y,field(r)-a,-a]]
   print([28,36,42,'fixed'][j],r,lo,'measured finite complete remaining',v,p,q,v-p)
   E.append([v,v-p,v-q])
 if len(E)==6:
  u,v,w=np.mean(np.array(E)**2,axis=0)**.5
  print('rms original finite complete pass',u,v,w,v<w)
