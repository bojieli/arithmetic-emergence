from model import *
both=cases[0][:-1]+cases[1][:-1]
for limited in (False,True):
 low=250;high=500
 for _ in range(6):
  ppm=high if _==0 else (low+high)//2
  ok=solve(both,ppm,('controlled' if limited else 'union')+str(ppm),limited)
  if not _ and not ok:break
  if ok:high=ppm
  else:low=ppm
 print('bracket',limited,low,high)
for tag in both:
 if tag in ['tr','symr']:continue
 label='omit'+tag
 ok=solve([v for v in both if v!=tag],499,label,True)
 if not ok:continue
 d=np.load(label+'.npz');x,y=d['x'],d['y'];p,t=get(tag)
 use=(p>=x[0])&(p<=x[-1])
 a=np.interp(p[use],x,y)
 lo,hi=0,5000
 for _ in range(25):
  mid=(lo+hi)*.5
  if check(a,t[use],mid)>0:lo=mid
  else:hi=mid
 print('omission',tag,sum(use),lo,hi)
