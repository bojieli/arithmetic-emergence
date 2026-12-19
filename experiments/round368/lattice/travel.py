from score import *
from scipy.integrate import cumulative_trapezoid
from itertools import product
import csv
def estimate(R,N,t,dx=.5,amp=1.,extra=False):
 p=np.fromfile(f'profile{R}.bin');m,A,B=p[:3];n=int(p[8]);s=p[9+n:]*amp**2
 r=.01*np.arange(n);f=r*s;psi=p[9:9+n]
 def F(a):return np.sign(a)*np.interp(abs(a),r,f)
 def S(d,t):
  q=np.maximum(d,1e-4)
  return np.where(t>0,(F(q)-.5*(F(q-t)+F(q+t)))/q,0)
 delta=np.arange(-4.5*R,4.5*R+dx/2,dx);tau=np.arange(0,N+4.5*R+dx/2,dx)
 x=tau[None,:]-delta[:,None];b=np.zeros_like(x)
 for i,j,k in product(range(-1,3),range(-1,2),range(-1,2)):
  d=np.sqrt((x-N*i)**2+N*N*(j*j+k*k));b+=S(d,tau[None,:])
 s=np.tanh(b)
 raw=-2*b
 full=np.exp(-s-.5*s*s-.25*np.tanh(4*s))-1
 def delay(y):
  weights=np.where(x<N,1.,np.where(x==N,.5,0.))
  weights[:,0]=.5
  return (weights*y).sum(axis=1)*dx
 out=[]
 for y in ([np.zeros_like(x),raw,full]+([raw*.5] if extra else [])):
  d=delay(y)
  corr=N+delta+d
  assert min(np.diff(corr))>0
  t0=np.interp(t,corr,N+delta)
  orig=6*S(N,t0)
  out.append((d[len(d)//2],orig,-m*cumulative_trapezoid(orig,t,initial=0)))
 return out
if __name__=='__main__':
 rows=[]
 for R in [16,20]:
  if not Path(f'isol{R}.json').exists():continue
  a1,x,y,m,A,B=get(f'period{R}');a2,v,z,*_=get(f'isol{R}')
  N=a1['args'][0];M=a2['args'][0];t=z['t'];n=len(t)
  d=y['s'][:n]-z['s'];phi=y['phase'][:n]-z['phase']
  peak=-3*m*A/(4*np.pi*N)
  valid=(t>=N-2*R)&(t<=min(N+3*R,np.sqrt(2)*N-3*R))
  def crossing(c):
   idx=np.nonzero(c<=peak)[0]
   if not len(idx):return np.nan
   i=idx[0];return t[i-1]-N+(peak-c[i-1])/(c[i]-c[i-1])*(t[i]-t[i-1])
  for dx in [.5,.25]:
   preds=estimate(R,N,t,dx)
   for title,(delay,h,k) in zip(['vacuum','first','inverse'],preds):
    print(R,dx,title,'delay actual predicted midpoint error center_rms phase_rms',*['%.6g'%f for f in (delay,crossing(d),crossing(h),crossing(h)-crossing(d),np.sqrt(np.mean((h-d)[valid]**2)),np.sqrt(np.mean((k-phi)[valid]**2)))])
  for i in range(n):
   rows.append([R,N,M,t[i],int(valid[i]),d[i],phi[i]]+[q for _,a,b in preds for q in [a[i],b[i]]])
 with open('travel.csv','w')as f:
  w=csv.writer(f);w.writerow(['R','N','M','t','valid','obs','phase','vac','vacphase','first','firstphase','inverse','inversephase']);w.writerows(rows)
