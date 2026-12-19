from compare import *
from scipy.optimize import minimize_scalar
def mean(d,t):
 y=np.log(d['amp'][t])
 def crit(T,full=False):
  X=np.stack([np.ones_like(t),t-t.mean(),np.cos(2*np.pi*t/T),np.sin(2*np.pi*t/T)],axis=1)
  p=np.linalg.lstsq(X,y,rcond=None)[0]
  if full:return p[0]
  return np.linalg.norm(y-X@p)
 grid=np.arange(300,1450,20)
 T=grid[np.argmin([crit(q) for q in grid])]
 T=minimize_scalar(crit,bounds=(T-20,T+20),method='bounded').x
 return crit(T,True),T
def score(f,c0,cc,base,data,t):
 def offset(d):
  rest,mov=d
  v,r=measure(d,t[0],'peak')
  a,T=mean(rest,t);b,P=mean(mov,t)
  return v,r,b-a,T,P
 a,b={'mixed':(-2.491887,-18.09746),'pure':(-3.20545,-19.77332)}[f]
 _,unit,amp0,_,_=offset(base)
 v,r,amp,T,P=offset(data)
 shift=pred(f,v,c0,cc)
 dc=(c0/cc-1)*v**2/(cc**2-v**2)/3
 observed=r/unit-1
 correction=(amp-amp0-a*dc)/b
 print(f,c0,cc,t[0],*[round(x,3) for x in [T,P,(amp-amp0)*1e3,1e3*a*dc,observed*1e6,shift*1e6,correction*1e6,(observed-shift-correction)*1e6]])
for f in ('mixed','pure'):
 unit=traces('../../round557/local/1.00',f) or traces('../../round518/breath/r503_4',f)
 for c0,cc,d in [(.92,1,'../../round545/slower'),(1.08,1,'../../round545/split')]+[(c,1,'../../round557/local/%.2f'%c) for c in (.98,1.02)]+[(1,c,'../../round567/neutral/%.2f'%c) for c in (.98,1.02)]:
  data=traces(d,f)
  if data is None:continue
  for start in [200,400]:score(f,c0,cc,unit,data,np.arange(start,2051))
