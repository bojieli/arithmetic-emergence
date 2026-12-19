import sys
sys.path.insert(0,'../../round903/feedback')
from score import *
def effect(r,j):
 def delta(k,q):
  ref=phase(f'../../round892/radial/isolated_{k}200_.04_724_1',j)
  cal=CubicSpline(ref,np.arange(len(ref)),extrapolate=False)
  def age(a):return cal(phase(f'{a}_{q}200_.04_720_1',j))
  return (age(r)-age(-10))*1e6
 return delta('m','mw')-delta('l','ww')
for j in [1,0,2,3]:
 for r in [48,80]:
  try:
   f=effect(r,j)
   a=gap(f'../../round903/feedback/{r}',j)-gap(0,j)
  except FileNotFoundError:print(j,r,'pending');continue
  for lo in [480,600]:
   x,y=rate(f,lo),rate(a,lo)
   print(j,r,lo,'fine coarse difference',x,y,x-y,abs(x-y)<.5)
