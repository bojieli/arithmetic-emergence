from wave import *
from scipy.optimize import brentq
@lru_cache(None)
def calc(w,h,R,i):return rates(w,h=h,R=R,branch=i)
for h,R in [(1,800),(1,1200),(.5,800)]:
 for i in range(4):
  def gap(w):
   if i==3:return np.log(calc(w,h,R,2)[2]/calc(w,h,R,1)[2])
   a,b,_=calc(w,h,R,i)
   return np.log(a/b)
  w=brentq(gap,.412,.415,xtol=5e-10)
  print('cross',h,R,i,'%.9f'%w,calc(w,h,R,i%3),flush=True)
