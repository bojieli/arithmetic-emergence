from run import *
from scipy.interpolate import PchipInterpolator
import csv
rows=[]
for h,d,a,eta in cases():
 if eta not in (0,.1,.25,.7) or d!=4:continue
 fn=lambda e:path(h,d,a,e).with_suffix('.extra.npz')
 if not fn(eta).exists() or not fn(-1).exists():continue
 q,r=[np.load(fn(e))['q'] for e in (eta,-1)]
 t=q[:,0];w=np.where((t>=128)&(t<=208))[0]
 for detector in [0,1]:
  params=[]
  for k in (1,2):
   o=6*k+12*detector
   x=q[:,o];v=4*np.diff(x)/np.sqrt(.95);assert max(abs(v))<1
   tau=np.r_[0,np.cumsum(np.sqrt(1-v*v)/4)]
   def signal(data):return data[:,o+1]+1j*data[:,o+2]
   def phase(data):
    z=signal(data)
    return -np.unwrap(np.angle(z/z[0]))
   p=phase(q);y=phase(r);z=signal(q)
   age=PchipInterpolator(y,t,extrapolate=False)(p)
   assert np.isfinite(age[:833]).all()
   kappa=np.imag((q[:,o+4]+1j*q[:,o+5])/z)
   m=np.sqrt((1-np.cos(2*np.pi*k/5))/4)
   rap=np.arcsinh(np.sqrt(.95)*kappa/m)
   rel=.5*(rap[1:]+rap[:-1])-np.arctanh(v)
   pred=np.r_[0,np.cumsum(np.diff(tau)*(np.cosh(rel)-1))]
   params.append((tau,age,pred,min(q[w,o+3]),min(abs(z/z[0])),min(np.diff(p)),max(np.diff(p)),np.polyfit(t[w],x[w],1)[0]/np.sqrt(.95)))
  T,U=[p[0][w] for p in params]
  i,j=np.where(np.minimum(T[None,:]-T[:,None],U[None,:]-U[:,None])>=32);i=w[i];j=w[j]
  def peak(y):return y[abs(y).argmax()]
  ob=[];pr=[]
  for tau,age,pred,*_ in params:
   def rate(y):return 1e6*(y[j]-y[i])/(tau[j]-tau[i])
   ob.append(rate(age-tau));pr.append(rate(pred))
  g=ob[1]-ob[0];b=pr[1]-pr[0]
  ret=min(p[3] for p in params);amp=min(p[4] for p in params)
  ok=all(p[5]>0 and p[6]<np.pi and p[7]>.14 for p in params)
  err=np.maximum.reduce([abs(g),abs(ob[0]),abs(ob[1])])
  row=dict(h=h,A=a,eta=eta,own=detector,first=peak(ob[0]),second=peak(ob[1]),pair=peak(g),model=peak(b),rmsGap=np.mean(g*g)**.5,rmsResidual=np.mean((g-b)**2)**.5,v1=params[0][7],v2=params[1][7],ret=ret,amp=amp,bad=sum(err>500),n=len(i),passAll=int(ok and max(err)<=500 and ret>.5 and amp>.05))
  if not detector:
   raw=np.load(path(h,d,a,eta))['q']
   assert np.max(abs(q[:,[6,7,8,12,13,14]]-raw[:,[6,7,8,10,11,12]]))<1e-9
  print(*[round(v,3) for v in row.values()])
  rows.append(row)
if len(rows)==32:
 with open('paths.csv','w') as f:
  wr=csv.DictWriter(f,fieldnames=rows[0]);wr.writeheader();wr.writerows(rows)
