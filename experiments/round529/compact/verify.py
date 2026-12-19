import numpy as np,csv
from run import name
from pathlib import Path
from functools import lru_cache
from scipy.integrate import cumulative_trapezoid
@lru_cache(None)
def load(job):
 with np.load(Path('data')/name(job)) as f:return dict(f)
t=np.arange(900,1101);slope=lambda x:np.polyfit(t,x,1)[0]
diff=[]
for row in csv.DictReader(open('scores.csv')):
 p,j,kind,h,dt,R,N,l=[row[k] for k in ('partner','j','kind','h','dt','R','N','step')]
 R=int(R);l=int(l)
 def obs(a):
    def m(s):return (R+s)*a[f'm0_{N}_{s}'][:,(R-52)//4]
    return (-m(2*l)+8*m(l)-8*m(-l)+m(-2*l))/(12*l)
 ref=load(('a',0,0,'rest',h,dt,1100))
 u=load((p,220,0,'flat' if kind in ('mirror','cut') else 'uniform',h,dt,1100))
 a=load((p,220,j,kind,h,dt,1100))
 meas=slope(a['phi'][t]-u['phi'][t])/slope(ref['phi'][t])
 pred=slope(cumulative_trapezoid((1+obs(a))*np.sqrt(1-a['v'][t]**2)-1-obs(u),t,initial=0))
 diff.append(abs(1e6*(meas-pred)-float(row['matched'])))
print(len(diff),'max ppm error',max(diff))
for k in ('source','clean'):
 if not (Path('data')/name(('b',220,0,k,2,.05,1100))).exists():continue
 a=load(('b',220,0,k,2,.05,1100))
 N=64;l=1
 for R in [80,88,96]:
    print(k,R,'incoming minus center ppm',1e6*slope(cumulative_trapezoid(obs(a)-a['mean'][t],t,initial=0)))
