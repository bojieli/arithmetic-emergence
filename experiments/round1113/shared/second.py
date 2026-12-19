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
both=cases[0][:-1]+cases[1][:-1]
for n in ['symr','tr']:
 solve([n,'tmatch'],335,'pair'+n)
for tag in both:
 if tag in ['tr','symr']:continue
 train=[v for v in both if v!=tag]
 vals=[]
 for ppm in (360,400):
  key='loo'+str(ppm)+tag
  assert solve(train,ppm,key,True)
  archive=np.load(key+'.npz')
  vals.append(evaluate(archive['x'],archive['y'],tag))
 vals+=[evaluate(*average(ts),tag) for ts in [train,['symr','tr']]]
 print('test',tag,*vals,flush=True)
