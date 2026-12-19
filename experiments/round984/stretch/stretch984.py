import sys,numpy as np
from pathlib import Path
root=Path('../../round976/stationary')
sys.path.insert(0,str(root))
import predict as model
from freeze import forecast
def state(q,m):
 s,h,dt,count=m
 prefix=root/'fields_' if s==1 else Path(f's{s}_fields_')
 return np.load(f'{prefix}{model.tag[q]}_{h}_{dt}_{count}.npz')
model.state=state
def trial(s,h=1.,dt=.0625,count=4):
 m=(s,h,dt,count)
 T=model.T=np.arange(int(528+552*s)+1)
 end=len(T)-374
 idx=T[end+285:end+366]
 print('stretch',m,'end',end, 'window',idx[0],idx[-1])
 o=[];e=[]
 for q in 'lmp':
  odd,even,field,readout=forecast(q,m)
  assert np.isfinite(odd).all() and np.isfinite(even).all()
  print(q,'odd,even ages overlap raw corr, even slope, neutral')
  o.append(odd[idx].mean(0));e.append(even[idx].mean(0))
  print(np.round(o[-1],4),np.round(e[-1],4),np.round(np.polyfit(idx,even[idx],1)[0],4),np.round(state(q,m)['y'][idx].mean()*model.E**2*1e6,5))
  print('passage rms even',np.round(np.mean(even[155:end+1]**2,0)**.5,3))
 a=np.array([o,e])
 r=np.mean(a*a,1)**.5
 print('RMS odd/even',r,'normalized',r/s,'range',np.ptp(a,axis=1),flush=True)
 return r
if __name__=='__main__':
 b=trial(1)
 for k in sys.argv[1:]:
  s=float(k) if '.' in k else int(k)
  a=trial(s)
  print('passes normalized even, absolute even',a[1,2]/s<b[1,2],a[1,2]<b[1,2])
