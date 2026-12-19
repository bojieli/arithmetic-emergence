import numpy as np
from pathlib import Path
from score import line, read
from scipy.signal import savgol_filter
from contextlib import redirect_stdout
import io
def center(a,b):
 x,y=[np.load('compact/'+p+'-centroid.npz') for p in [a,b]]
 with redirect_stdout(io.StringIO()):r=read(a);s=read(b)
 t=np.arange(len(x['center']))
 v=s['params'][3]
 G=1/np.sqrt(1-v*v)
 L=lambda k:line(k,2000,8000)
 u,w=L(x['center']),L(y['center'])
 g=np.sqrt((1-u*u)/(1-w*w))
 d=L(s['phase']);rest=L(r['phase'])
 tm=y['center']-v*t
 e=G*1e6
 print(a,b)
 print('v intensity centroid',u,w,'v E150 centroid',line(x['energy'],20,80)/100,line(y['energy'],20,80)/100)
 print('phase gradient mean vs expected',np.mean(y['grad'][2000:]),d*G*G*v)
 print('shift ppm by gamma, tracker, observed gradient prediction',(g/G-1)*1e6,(L(y['phase'])/L(x['phase'])-d/rest)*e,-L(tm*y['grad'])*e/rest)
 print('net ppm',1e6*(g*L(y['phase'])/L(x['phase'])-1))
 for window in [201,501,1001]:
  def age(q):
   vel=savgol_filter(q['center'],window,2,deriv=1)
   assert abs(vel).max()<1
   r=np.sqrt(1-vel*vel)
   return np.r_[0,np.cumsum((r[1:]+r[:-1])/2)]
  ref=np.interp(age(y),age(x),x['phase'])
  print('centroid proper-time ppm',window,1e6*(L(y['phase'])/L(ref)-1))
for r,v in [('rest','moving'),('freer','freem'),('timer','timem'),('finer','finem'),('wider','widem'),('symr','symm'),('rest','match'),('wider','widematch'),('timer','timematch'),('tr','tm'),('tr','tmatch')]:
 if all(Path('compact/'+tag+'-centroid.npz').exists() for tag in [r,v]):center(r,v)
