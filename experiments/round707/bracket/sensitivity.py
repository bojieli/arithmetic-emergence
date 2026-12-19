from compact import *
from step import values
from scipy.optimize import brentq
from scipy.interpolate import PchipInterpolator
def resp(y):
 return (np.sinc(y)+.5*(np.sinc(y-1)+np.sinc(y+1)))**2
T=400000
print('1% loss angular mistuning',brentq(lambda x:resp(x)-.99,0,.5)*2*np.pi/T)
def root(R,w):
 x=np.log(R)
 if not np.all(np.diff(x)>0) or not x[0]<0<x[-1]:return np.nan
 return np.interp(0,x,w)
rows=values()
summary={}
for dt in [.025,.05]:
 vals=[];w=[]
 for key in 'abcd':
  f=Path(f'{key}_{str(dt)[1:]}.npz')
  if not f.exists():continue
  d=np.load(f)
  def get(i=0,j=0,r=52):return score(d[f'w{i}'],d[f'z{i}'][j],dt,r)[[2,6]]
  a=get()
  alt=np.array([get(j=j) for j in range(6)]+[get(r=76),get(i=1),get(i=2)])
  delta=targets[key][1:3]-d['w0'][1:]
  print(key,dt,'error x1e6',delta*1e6)
  for name,j,dw in [('plus',2,2e-6),('minus',3,-2e-6),('fixed',4,delta),('shifted',5,delta-delta.mean())]:
   print('  ',name,'rate retention',alt[j]/a,'Hann',resp(dw*T/(2*np.pi)))
  r=rows[key,dt]
  ar=alt[:,1]/alt[:,0]
  vals.append(np.r_[ar,ar[0]*r[1][3]/r[2][3]])
  w.append(targets[key][0])
 if len(vals)<4:continue
 arr=np.array(vals).T;summary[dt]=arr
 for k,v in zip('primary single plus minus fixed shifted radial early late corrected'.split(),arr):
  print(dt,k,'interpolated',root(v,w),'max ratio change %',max(abs(v/arr[0]-1))*100)
if len(summary)==2:
 out=np.exp((4*np.log(summary[.025])-np.log(summary[.05]))/3)
 for k,v in [('raw',out[0]),('corr',out[-1]),('poles',[targets[x][-1] for x in 'abcd'])]:
  print(k,v,'dt->0 linear',root(v,w),'PCHIP',brentq(PchipInterpolator(w,np.log(v)),w[0],w[-1]))
