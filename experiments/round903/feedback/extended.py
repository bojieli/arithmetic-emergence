from score import *
f=np.load('../../round902/roundtrip/pilot1.0_0.125.npz')['R'][:,0,1,:721]
f=1e6*(f[1]-f[0])
for j in [1,0,2,3]:
 a=gap(0,j)
 for r in [24,48,80]:
  try:b=gap(r if r!=24 else '../../round904/control/24',j)
  except FileNotFoundError:continue
  for lo in [480,600,660]:
   x,y=rate(f-a,lo),rate(f-b,lo)
   print([28,36,42,'fixed'][j],r,lo,'before after effect halved',x,y,x-y,abs(y)<abs(x)/2)
