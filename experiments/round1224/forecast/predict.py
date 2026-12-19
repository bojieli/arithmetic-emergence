from runs import *
from scipy.interpolate import CubicSpline,PchipInterpolator
from functools import lru_cache
import csv
A=.009208151015845567
T=np.arange(2369)/8
def save(name,rows):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def phase(z):return -np.unwrap(np.angle(z/z[0]),axis=0)
@lru_cache(None)
def samples(j,d,r):return np.fft.fft(np.load(file(j,d,r))['q'],axis=-1)/5
@lru_cache(None)
def transform(r):
 X=t.copy()
 for i in range(10):
  f,bg=null(t-X/c,r)
  X-=c*(t+X/c-f)/(1+bg**2)
 return t+X/c,bg
def predict(j,d,r,a):
 eps=A*a
 tau,rho=transform(r)
 qr=samples(j,d,1);qm=samples(j,d,r)
 def mode(y):return y[:,:,1:3].transpose(1,0,2)
 u=mode(qr)[0]
 assert np.max(abs(u-mode(qm)[0]))<1e-11
 P=CubicSpline(T,phase(u))
 M=P(tau,1);H=P(tau,2)
 def components(q):
  u,v,z,b,g=mode(q)
  interp=lambda z:CubicSpline(T,-z.imag)
  x=v/u
  return [interp(w) for w in [x,z/u,b/u,g/u,-.5*x*x]]
 R=components(qr);Y=components(qm)
 diffs=[(p(tau)-q(tau))/M for p,q in zip(Y,R)]
 e1=diffs[0]
 inv=-(e1*R[0](tau,1)+.5*H*e1*e1)/M
 res={k:w*eps**2 for k,w in zip(['mean','coupled','cubic','log'],diffs[1:])}
 res['inv']=inv*eps**2
 res['second']=eps*e1
 res['all']=sum(res.values())
 res['no_mean']=res['all']-res['mean']
 def raw(y):
  u,v,z,b,g=mode(y)
  return u+eps*v+eps**2*(z+b+g)
 def cal(Q,U):
  a=[];p=phase(Q);b=phase(U)
  for k in [0,1]:
   if min(np.diff(p[:,k]))<=0 or min(np.diff(b[:,k]))<=0:return None
   a.append(PchipInterpolator(p[:,k],T,extrapolate=False)(b[:,k])-tau)
  return np.array(a).T
 z=cal(raw(qr),CubicSpline(T,raw(qm))(tau))
 if z is not None and np.isfinite(z).all():res['raw']=z
 E=eps**2*CubicSpline(T,qm[:,1,0].real)(tau)
 F=eps**2*CubicSpline(T,qr[:,1,0].real)(tau)
 return tau,res,E,F
@lru_cache(None)
def idx(r,start):
 tau,rho=transform(r);w=np.arange(start*4,len(t))
 i,k=np.where(tau[w][None,:]-tau[w][:,None]>=32-1e-10)
 i=w[i];k=w[k];return i,k,1e6/(tau[k]-tau[i])
def stat(r,start,x):
 i,k,g=idx(r,start)
 e,f=[(z[k]-z[i])*g for z in x.T];gap=f-e
 peak=lambda z:z[np.argmax(abs(z))]
 return dict(light=peak(e),heavy=peak(f),gap=peak(gap),common=peak(.5*(e+f)),rms_light=np.sqrt(np.mean(e*e)),rms_heavy=np.sqrt(np.mean(f*f)),rms_gap=np.sqrt(np.mean(gap*gap)),bad=sum(np.maximum.reduce([abs(e),abs(f),abs(gap)])>500),n=len(gap))
if __name__=='__main__':
 rows=[]
 for j,d,r in cases():
  if r==1:continue
  for a in [1,.0625]:
   tau,errors,e,f=predict(j,d,r,a)
   for start in [0,184]:
    for name,x in errors.items():
     if j!=3 and name!='all':continue
     rows.append(dict(h=2.**-j,d=d,r=r,A=a,start=start,name=name,**stat(r,start,x)))
 save('predictions',rows)
