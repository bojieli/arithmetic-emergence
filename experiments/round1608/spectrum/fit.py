import numpy as np,json,csv
from scipy.optimize import minimize_scalar
y=np.fromfile('table.bin').reshape(2,-1,2)[0]
t=np.arange(len(y))*.5
def fit(v,n):
 a=t[:n];r=v[:n]-a
 w=[];X=np.column_stack([np.ones(n),a])
 for k in range(49):
  b=np.linalg.lstsq(X,r,rcond=1e-12)[0]
  err=r-X@b
  if k in (0,4,8,16,24,32,48):
   yield k,dict(freq=w.copy(),coef=b.tolist())
  if k==48:break
  size=65536;df=4*np.pi/size
  spec=abs(np.fft.rfft(err,size))
  offset=int(np.ceil(2*np.pi/a[-1]/df))
  ix=offset+np.argmax(spec[offset:])
  f=minimize_scalar(lambda z:-abs(err@np.exp(1j*z*a)),bounds=((ix-1)*df,(ix+1)*df),method='bounded',options={'xatol':1e-12}).x
  w.append(f)
  X=np.column_stack([X,np.cos(f*a),np.sin(f*a)])
def apply(m):
 v=m['coef'][0]+(1+m['coef'][1])*t
 for i,f in enumerate(m['freq']):v+=m['coef'][2+2*i]*np.cos(f*t)+m['coef'][3+2*i]*np.sin(f*t)
 return v-v[0]
models={};rows=[]
for end in (1200,2400,3592):
 n=2*end+1
 for (k,p),(l,q) in zip(*(fit(v,n) for v in y.T)):
  assert k==l
  models[f'{end}_{k}']=[p,q]
  z=np.column_stack([apply(p),apply(q)])
  for label,sl in [('fit',slice(0,n)),('later',slice(n-1,None))]:
   d=(z-y)[sl]
   if len(d)<2:continue
   row=dict(end=end,k=k,where=label,step=np.diff(z,axis=0).min(),gap=np.abs(d[:,0]-d[:,1]).max())
   for length in (32,120,1200):
    m=2*length
    if len(d)>m:
     r=(d[m:]-d[:-m])*1e6/length
     row[str(length)]=max(abs(r).max(),abs(r[:,0]-r[:,1]).max())
   rows.append(row)
   print(end,k,label,*[round(float(row.get(str(f),-1)),3) for f in (32,120,1200)],round(row['gap'],5),round(row['step'],4))
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
open('models.json','w').write(json.dumps(models))
