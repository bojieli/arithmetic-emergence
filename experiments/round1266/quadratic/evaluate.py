from run import *
from scipy.interpolate import PchipInterpolator
s=Path('../../round1254/echo/score.py').read_text()
exec(s[s.index('def signal('):s.index('def residual(')]+s[s.index('def score('):s.index('def analyze(')])
old=Path('../../round1263/blind')
b=1 if len(sys.argv)>1 else .05
def rel(p,y):return np.linalg.norm(p-y)/np.linalg.norm(y)
for h in [.5,1]:
 ref=np.load(old/path((1,'full',h,0,0)))['q']
 for k in cases:
  y=[];peak=age=0
  for sign in [b,-b]:
   r=np.load(path((1,'full',h,k,sign)))['q']
   t=r['t'];T=t+sign*delay(t,k)
   assert min(r['inner']/np.maximum(r['non'],r['non'][0]))>.5
   e=[]
   for m in 'ab':
    p=signal(r,m,'positive')[0];q=signal(ref,m,'positive')[0]
    e.append(PchipInterpolator(q,ref['t'],extrapolate=False)(p)-T)
   assert np.isfinite(e).all()
   for v in [*e,e[1]-e[0]]:
    z=score(t,T,v);peak=max(peak,abs(z['peak']));age=max(age,z['age'])
   y.append(np.stack(e,axis=1)[t>=1200])
  a=(y[0]-y[1])/(2*b)
  even=(y[0]+y[1])/(2*b*b)
  f=f'forecast_{k}_{h}.npy'
  if b==1:
   pred,common=np.load(f)
   both=np.array([pred+common,common-pred])
   print(k,h,rel(pred,a),rel(np.array([pred,-pred]),np.array(y)),rel(both,np.array(y)),*[rel(both[i],y[i]) for i in [0,1]],rel(common,even),peak,age)
  else:
   np.save(f,np.stack([a,even]));print(k,h,np.sqrt(np.mean(a*a)))
