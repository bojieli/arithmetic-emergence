import csv,numpy as np
from pathlib import Path
from functools import lru_cache
from scipy.integrate import cumulative_trapezoid
from run import name
@lru_cache(None)
def read(job):
 with np.load(Path('data')/name(job)) as a:return dict(a)
diff=[]
for row in csv.DictReader(open('scores.csv')):
 if row['N']!='64':continue
 p,D,j,h,dt,R,l=[row[k] for k in 'source D j h dt R step'.split()]
 def data(p,D,j,kind):return read((p,D,j,kind,h,dt,1100))
 a=data(p,D,j,'reverse')
 u=data(p,D,0,'uniform')
 b=data('b',0,0,'rest')
 R=int(R);l=int(l)
 t=np.arange(900,1101)
 def get(f):
    def m(s):return (R+s)*f[f'm0_64_{s}'][:,(R-52)//4]
    return (-m(2*l)+8*m(l)-8*m(-l)+m(-2*l))/(12*l)
 slope=lambda x:np.polyfit(t,x,1)[0]
 y=slope(a['phi'][t]-u['phi'][t])/slope(b['phi'][t])
 pred=slope(cumulative_trapezoid((1+get(a))*np.sqrt(1-a['v'][t]**2)-1-get(u),t,initial=0))
 diff.append(abs(1e6*(y-pred)-float(row['matched'])))
print('recomputed',len(diff),'max discrepancy ppm',max(diff))
for j in [0,1,-1]:
 x=Path(f'data/a_220_{j}_reverse_2_0.05_1100.npz')
 if not x.exists():continue
 a=np.load(x)
 b=np.load(f'../../round511/shell/data/sab_220_{j}_reverse_2_0.05_1100.npz')
 print('R511 replay shift',j,'max differences trajectory, phase, m64',max(abs(a['x'][900:]+110-b['x1'])),max(abs(a['phi'][900:]-b['phi1'])),np.max(abs(a['m0_64_1']-b['m1_64_1'])))
