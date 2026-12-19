from runs import *
from scipy.interpolate import PchipInterpolator,CubicSpline
import csv
B=.95;g=np.sqrt(1.25);v=np.sqrt(B/5)
def mass(K):return np.sqrt((2-2*np.cos(2*np.pi*K/5))/8)
def save(name,rows):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
codes={'rigid':(0,0),'both':(1,1),'moving':(0,1),'tilt2':(0,2)}
def stats(d,s,t):
 x,y=[-np.unwrap(np.angle(z/z[0])) for z in [d,s]]
 tau=t/g
 a=PchipInterpolator(x,t,extrapolate=False)(y);assert np.isfinite(a).all()
 i,k=np.where(tau[None,:]-tau[:,None]>=20)
 w=((a[k]-a[i])/(tau[k]-tau[i])-1)*1e6;l=np.argmax(abs(w))
 return dict(phase=max(abs(y-CubicSpline(t,x)(tau))),whole=1e6*(a[-1]/tau[-1]-1),peak=w[l],start=t[i[l]],end=t[k[l]],rms=np.sqrt(np.mean(w*w)),bad=np.sum(abs(w)>500),n=len(w),amp=min(min(abs(z/z[0])) for z in (d,s)),stepmin=min(min(np.diff(p)) for p in (x,y)),stepmax=max(max(np.diff(p)) for p in (x,y)))
def measure():
 rows=[];fields=[]
 for j,a,m,b,r,K,c,W in tasks():
  if c or m:continue
  key=dict(h=2.**-j,A=a,W=W,K=K,edge=b,div=r)
  def data(m,c):return np.load(path(j,a,m,b,r,K,c,W))['q']
  t=np.arange(481)/8
  def z(q):return q[:,1]+1j*q[:,2]
  for name,(i,k) in codes.items():rows.append(dict(**key,case=name,**stats(z(data(0,i)),z(data(1,k)),t)))
  for m in [0,1]:
   for c in range(2+m):
    q=data(m,c)
    eta=mass(K)*(g if m else 1)
    e=eta**2*A0**2/4
    order=lambda Q:-(Q[:,1]*Q[:,4]-Q[:,2]*Q[:,3])/(eta*A0**2/4)
    fields.append(dict(**key,moving=m,corr=c,energy=q[0,5],cost=1e6*(q[0,5]/data(m,0)[0,5]-1),drift=max(abs(q[:,5]/q[0,5]-1)),local=min(q[:,6])/q[0,5],current=min(order(q))/a**2))
 save('rates',rows);save('fields',fields)
if __name__=='__main__':
 A0=.009208151015845567;measure()
