from model import *
def evaluate(x,y,tag):
 p,t=get(tag)
 use=(p>=x[0])&(p<=x[-1])
 a=np.interp(p[use],x,y)
 lo,hi=0.,5000.
 for i in range(30):
  mid=(lo+hi)/2
  if check(a,t[use],mid)>0:lo=mid
  else:hi=mid
 assert hi<5000
 return round(hi,3),sum(use).item()
def average(tags):
 series=[get(v) for v in tags]
 knots=np.unique(np.concatenate([p for p,t in series]))
 out=[]
 for x,y in series:
  ref=np.interp(knots,x,y)
  for end in [0,-1]:
   mask=knots<x[0] if end==0 else knots>x[-1]
   ref[mask]=y[end]+2.45*(knots[mask]-x[end])
  out.append(ref)
 return knots,np.mean(out,axis=0)
