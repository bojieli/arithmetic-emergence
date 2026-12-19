import sys,json,hashlib,numpy as np
flip=(int(sys.argv[2])//10)%10
def maximum(e,t,lag=1200):
 r=0.;w=(0.,0,1200)
 for s in (1,-1):
  v=e*(s*1e6)
  for _ in range(40):
   u=v-r*t
   z=u[lag:]-np.minimum.accumulate(u[:-lag])
   j=int(z.argmax())+lag
   if z[j-lag]<1e-5:break
   i=int(u[:j-lag+1].argmin())
   r=float((v[j]-v[i])/(t[j]-t[i]))
   w=(r,i,j)
  else:raise AssertionError()
 return w
raw=np.fromfile(sys.argv[1],dtype='<f8')
assert np.isfinite(raw).all()
info=dict(sha256=hashlib.sha256(raw).hexdigest(),rows=[])
data=raw[:19201*78].reshape(-1,6,13)
d=raw[19201*78:].reshape(301,6,7)
assert np.all(d[0,:,1]>0)
energy=float(np.max(abs(d[:,:,0]/d[0,:,0]-1)))
charge=float(np.max(abs(d[:,:,[3,5]]/d[0,:,[3,5]].reshape(2,6).T-1)))
ret=float(np.min(d[:,:,[2,4,6]]/d[0,:,[1,3,5]].reshape(3,6).T))
info.update(energy=energy,charge=charge,ret=ret)
for stride in (4,1):
 t=np.arange(19201)[::stride]*.125
 mask=(t>=500)&(t<=2300);T=t[mask]
 a=data[::stride];lag=256//stride
 for j,e in [(0,0),(1,.08),(2,-.08)]:
  for site in range(3):
   ok=energy<=1e-5 and charge<.001 and ret>=.5
   ys=[];rs=[];low=1.
   for b in [0,3]:
    for trial,i in enumerate([b,b+j]):
     z=a[:,i,4*site:4*site+4:2]+1j*a[:,i,4*site+1:4*site+4:2]
     p=np.unwrap(np.angle(z),axis=0)
     low=min(low,float(np.min(abs(z/z[0]))))
     ok &= np.diff(p,axis=0).min()>0 and np.diff(p,axis=0).max()<np.pi and low>.05
     if not trial:base=(p[t==500][0]-p[t==100][0])/400
     else:
      for k in range(2):
       ok &= base[k]>0
       rs.append(a[mask,i,-1] if site==2 else np.full_like(T,10*site))
       ys.append(p[mask,k]/base[k])
   def F(x):
    def step(center,width):
     u=np.clip((x-center)/width,-1.,1.)
     return 16/35+u-u**3+3*u**5/5-u**7/7
    return x+72*e*(step(1440 if flip else 960,72)-step(960 if flip else 1440,144))
   r=np.column_stack(rs)/np.sqrt(.95/4)
   C=(F(T[:,None]+r)+F(T[:,None]-r))/2
   Y=np.column_stack(ys)
   Y-=Y[:1].copy();C-=C[:1].copy()
   err=Y-C
   assert np.diff(C,axis=0).min()>0
   rates=max(maximum(x,c,lag)[0] for x,c in zip(err.T,C.T))
   pairs=max(maximum(Y[:,k]-Y[:,l],.5*(C[:,k]+C[:,l]),lag)[0] for k in range(4) for l in range(k))
   spread=float(np.ptp(Y,axis=1).max());peak=float(abs(err).max())
   late=T>=1700
   assert np.max(abs(C[late]-(T[late,None]-500)))<1e-8
   latepair=max(maximum(Y[late,k]-Y[late,l],T[late],lag)[0] for k in range(4) for l in range(k))
   info['rows'].append(dict(latepair=latepair,lateoffset=float(np.ptp(Y[late],axis=1).max()),site=site,sign=j,stride=stride,valid=bool(ok),low=low,rates=rates,pairs=pairs,spread=spread,peak=peak,passed=bool(ok and max(pairs,rates)<=500 and max(spread,peak)<=.05)))
print(json.dumps(info,allow_nan=False))
