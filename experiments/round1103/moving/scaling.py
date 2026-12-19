from score import *
import io
from contextlib import redirect_stdout
for a,b in [('rest','moving'),('rest','match'),('timer','timem'),('timer','timematch'),('finer','finem'),('wider','widem'),('wider','widematch'),('symr','symm'),('tr','tm'),('tr','tmatch')]:
 if not Path('compact/'+b+'.npz').exists():continue
 with redirect_stdout(io.StringIO()):x=read(a);y=read(b)
 G=1/np.sqrt(1-y['params'][3]**2)
 dt=x['params'][2]
 mass=2/dt*np.arcsin(m*dt/2)
 sr=line(x['phase'],2000,8000)
 sm=line(y['phase'],2000,8000)
 observed=1e6*(G*sm/sr-1)
 E=lambda item:np.r_[item['total'],np.median(item['energies'][60:],axis=0)]
 ratio=E(y)/G/E(x)
 pred=-1e6*(mass/sr-1)*(ratio**2-1)
 print(a,b,'observed',observed,'E ratios total, E50, E100, E150',ratio,'predictions',pred)
