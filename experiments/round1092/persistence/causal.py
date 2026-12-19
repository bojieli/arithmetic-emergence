import csv,numpy as np
from pathlib import Path
def gradient(x,n):
 t=np.arange(n)-.5*(n-1)
 return np.correlate(x,t,mode='valid')/(t@t)
def causal_speed(x,n):
 return np.r_[[gradient(x[:k],k)[0] for k in range(2,n)],gradient(x,n)]
def metrics(r):
 family,case,h,dt=[r[k] for k in ('family','case','h','dt')]
 def load(k):return np.load(f'compact/{family}_{k}_{case}_900_{h}_{dt}.npz')['data']
 a,b=load('rest'),load('motion')
 for j in range(2):
  q,p=a[j,2],b[j,2];x=b[j,0]
  lab=gradient(p,101)[200:]/gradient(q,101)[200:]-np.sqrt(1-gradient(x,101)[200:]**2)
  for n in [11,21,41]:
   v=causal_speed(x,n)
   tau=np.r_[0,np.cumsum(np.sqrt(1-v*v))]
   assert np.isfinite(tau).all() and np.all(tau<=np.arange(901)+1e-7)
   pred=np.interp(tau,np.arange(901),q)
   y=p-pred
   err=(y[300:]-y[200:-100])/(q[300:]-q[200:-100])
   g=gradient(y,101)[200:]/gradient(q,101)[200:]
   out={k:r[k] for k in ('family','case','h','dt','loc_pass','time_pass','usable')}
   out.update(track=['peak','centroid'][j],history=n,max_speed=max(abs(v)),end=1e6*(y[-1]-y[200])/(q[-1]-q[200]))
   for key,val in [('lab',lab),('err',err),('slope',g)]:
    peak=np.argmax(abs(val))
    out[key+'_max']=val[peak]*1e6
    out[key+'_at']=int(peak)+300
    out[key+'_rms']=1e6*np.mean(val**2)**.5
    out[key+'_pass']=int(int(r['usable']) and abs(1.e6*val[peak])<=500)
   yield out
rows=[a for r in csv.DictReader(open('pairs.csv')) for a in metrics(r)]
with open('causal.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
for x in rows:
 if x['history']==21 and x['track']=='peak':
  print(x['family'],x['case'],x['h'],x['dt'],*(f'{k}={x[k]:.5f}' for k in ['max_speed','end','lab_max','err_max','err_rms','slope_max']))
for j in ['peak','centroid']:
 for n in [11,21,41]:
  for k in ['lab','err','slope']:
   print(j,n,k,[(r['family'],r['case']) for r in rows if r['track']==j and r['history']==n and r[k+'_pass'] and (r['h'],r['dt'])==('1.25','0.05')])
