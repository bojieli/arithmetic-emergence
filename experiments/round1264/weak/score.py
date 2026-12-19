from run import *
from scipy.interpolate import PchipInterpolator
import csv
s=Path('../../round1254/echo/score.py').read_text()
exec(s[s.index('def signal('):s.index('def residual(')])
old=Path('../../round1263/blind')
odd=np.load(old/'odd.npz')
def rel(y,x):return np.linalg.norm(y-x)/np.linalg.norm(x)
rows=[]
for h in [.5,1]:
 ref=np.load(old/path((1,'full',h,0,0)))['q']
 for k in cases:
  signals=[]
  for b in [.1,.05]:
   y=[]
   for sign in [b,-b]:
    r=np.load(path((1,'full',h,k,sign)))['q']
    t=r['t'];T=t+sign*delay(t,k)
    e=[]
    for m in 'ab':
     p=signal(r,m,'positive')[0];q=signal(ref,m,'positive')[0]
     e.append(PchipInterpolator(q,ref['t'],extrapolate=False)(p)-T)
    y.append(np.stack(e,axis=1)[t>=1200])
   signals.append((y[0]-y[1])/(2*b))
  a,c1=signals
  z=odd[f'{k}_{h}_full'][t>=1200]
  x=np.load(old.parent/'tangent'/(k+'.npz'))['e'][t>=1200]
  rows.append(dict(h=h,k=k,consistency=rel(a,c1),tenth=rel(a,z),twentieth=rel(c1,z),feedback=rel(x,c1)))
  print(h,k,*[round(v,6) for v in list(rows[-1].values())[2:]])
with open('results.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
