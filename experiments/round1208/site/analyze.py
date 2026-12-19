from runs import *
import csv
from scipy.interpolate import PchipInterpolator,CubicSpline
base=Path('../../round1206/local/data')
t=np.arange(481)/8;tau=t/np.sqrt(1.25);I,J=np.where(tau[None,:]-tau[:,None]>=20)
def previous(j,a,m,b,r,K,c,W):
 return np.load(base/f'{j}_{a}_{m}_{b}_{r}_{K}_{c}_{W}.npz')['q']
def save(name,rows):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def phase(q):
 z=q[:,1]+1j*q[:,2];return -np.unwrap(np.angle(z/z[0]))
def stats(err):
 w=1e6*(err[J]-err[I])/(tau[J]-tau[I]);l=np.argmax(abs(w))
 return dict(peak=w[l],whole=1e6*err[-1]/tau[-1],start=t[I[l]],end=t[J[l]],rms=np.sqrt(np.mean(w*w)),bad=sum(abs(w)>500))
def read(j,a,K,W,l,d,c,r,b):
 ref=previous(j,a,0,b,r,K,0,W)
 old=previous(j,a,1,b,r,K,2,W)
 rigid=previous(j,a,1,b,r,K,0,W)
 q=np.load(path(j,a,K,W,l,d,c,r,b))['q']
 x,y=phase(ref),phase(q)
 R=PchipInterpolator(x,t)
 err=R(y)-tau
 assert np.isfinite(err).all()
 amp=np.linalg.norm(q[:,1:3],axis=1)
 return err,dict(**stats(err),phase=max(abs(y-CubicSpline(t,x)(tau))),minamp=min(amp/amp[0]),stepmin=min(np.diff(y)),stepmax=max(np.diff(y)),local=min(q[:,6])/q[0,5],energy=q[0,5],cost=1e6*(q[0,5]/rigid[0,5]-1),drift=max(abs(q[:,5]/q[0,5]-1)),shift=max(abs(phase(old)-y)),previous=stats(R(phase(old))-tau)['peak'],rms_previous=stats(R(phase(old))-tau)['rms'])
def measure():
 rates=[];pairs=[]
 for key in tasks():
  j,a,K,W,l,d=key
  if K==2:continue
  for c,r,b in cases(*key):
   if not all(path(j,a,k,W,l,d,c,r,b).exists() for k in (1,2)):continue
   meta=dict(h=2.**-j,A=a,W=W,linear=l,jet=d,corr=c,div=r,edge=b)
   errs=[]
   for k in [1,2]:
    err,data=read(j,a,k,W,l,d,c,r,b)
    rates.append(dict(**meta,K=k,**data));errs.append(err)
   pairs.append(dict(**meta,**stats(errs[1]-errs[0])))
 save('rates',rates);save('pairs',pairs)
if __name__=='__main__':measure()
