import numpy as np
from scipy.optimize import minimize_scalar
from pathlib import Path
def oscillation(t,x):
 times=t-t.mean()
 def fit(P,show=False):
  a=2*np.pi*times/P
  A=np.stack([np.ones_like(a),times,np.cos(a),np.sin(a)],axis=1)
  b=np.linalg.lstsq(A,x,rcond=None)[0]
  e=((A@b-x)**2).mean()
  return (P,np.hypot(*b[2:]),1-e/np.var(x)) if show else e
 P=minimize_scalar(fit,bounds=(640,770),method='bounded').x
 return fit(P,True)
for mode,dt in [('equil',.1),('equil',.05),('native',.1),('equil',.15),('equil',.025)]:
 step=3 if dt in [.15,.025] else 1
 tag='verify' if step==3 else 'long'
 try:
  plus,minus=[np.log(np.load('width/'+tag+'_size_mixed_'+mode+'_'+str(e)+'_1_'+str(dt)+'_450.npz')['amp']) for e in [.0002,-.0002]]
 except FileNotFoundError:continue
 t=step*np.arange(len(plus))
 data=np.stack([(plus-minus)/.0004,(plus+minus)/2])
 rec=[]
 for i in range(0,47000,3000):
  sl=slice(i//step,(i+3000)//step)
  vals=np.array([oscillation(t[sl],x[sl]) for x in data])
  print(mode,dt,i,vals.ravel().round(7))
  rec.append(vals[:,1])
 for low in [3,6,8]:
  print(mode,dt,'growth',low*3000,np.polyfit(np.arange(low,len(rec))*3000,np.log(rec[low:]),1)[0])
