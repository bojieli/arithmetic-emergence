import numpy as np
from pathlib import Path
import csv
from scipy.integrate import cumulative_trapezoid
from functools import lru_cache
@lru_cache(None)
def read(name):
 with np.load('data/'+name+'.npz') as z:return dict(z)
errs=[]
for row in csv.DictReader(open('out.csv')):
 if row['kind'] not in ('pair','reverse') or row['N']!='64':continue
 def get(d,j,k):return read('_'.join(['b',str(d),str(j),k,row['h'],row['dt'],'1100']))
 u=get(row['D'],0,'uniform')
 a=get(row['D'],row['j'],row['kind'])
 b=get(0,0,'rest')
 i=(int(row['R'])-52)//4
 l=int(row['step'])
 r=int(row['R'])
 def power(f):
    def m(s):return (r+s)*f[f'm0_64_{s}'][:,i]
    return (-m(2*l)+8*m(l)-8*m(-l)+m(-2*l))/(12*l)
 t=np.arange(900,1101)
 rate=lambda x:np.polyfit(t,x,1)[0]
 meas=rate(a['phi'][t]-u['phi'][t])/rate(b['phi'][t])
 pred=rate(cumulative_trapezoid(power(a)-power(u),t,initial=0))
 errs.append(abs((meas-pred)*1e6-float(row['uniform_ref'])))
print('rates',len(errs),'max discrepancy ppm',max(errs))
for f in sorted(Path('data').glob('w_*.npz')):
 w=np.load(f)['center']
 z=np.load(f.with_name(f.name.replace('w_','b_')))
 print(f,'angular replay max amplitude and phase differences',abs(abs(w)-z['amp']).max(),abs(np.unwrap(np.angle(w))-z['phi']).max())
