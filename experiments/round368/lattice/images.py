from score import *
from itertools import product
from scipy.integrate import cumulative_trapezoid
import csv
def image(R,N,t):
 p=np.fromfile(f'profile{R}.bin');m,A,B=p[:3];n=int(p[8]);r=.01*np.arange(1,n);psi=p[10:9+n]
 bound=(t[-1]+R*4.5)/N
 rng=range(-math.ceil(bound),math.ceil(bound)+1)
 b=np.array([a*a+c*c+d*d for a,c,d in product(rng,repeat=3)])
 counts=np.bincount(b[(b>0)&(b<=bound**2)]) if (b>0).any() else []
 ans=np.zeros_like(t)
 for j,count in enumerate(counts):
  if count==0:continue
  D=N*np.sqrt(j);theta=np.maximum(0,np.minimum(t[:,None],D+r)-abs(D-r))
  ans-=count*m*.01/(2*D)*(theta@(r*psi**2))
 return ans
rows=[]
for R in [16,20]:
 if not Path(f'isol{R}.json').exists():continue
 a1,x,y,m,A,B=get(f'period{R}');a2,v,z,*_=get(f'isol{R}')
 N=a1['args'][0];M=a2['args'][0];t=z['t'];n=len(t)
 assert np.array_equal(t,y['t'][:n])
 d=image(R,N,t)-image(R,M,t);phi=-m*cumulative_trapezoid(d,t,initial=0)
 central=y['s'][:n]-z['s'];phase=y['phase'][:n]-z['phase'];mean=y['sbar'][:n]-z['sbar']
 for i in range(n):rows.append([R,N,M,t[i],t[i]/B,central[i],d[i],phase[i],phi[i],mean[i]])
 for title,sel in [('early',t<N-4.5*R),('six',abs(t-N)<R),('late',(t>=3*B)&(t<=4*B)),('past',(t>=N+R)&(t<=4*B)),('all',t<=4*B)]:
  out=[]
  for obs,pred in [(central,d),(phase,phi)]:
   out.extend([obs[sel].mean(),pred[sel].mean(),np.sqrt(np.mean((obs[sel]-pred[sel])**2)),max(abs(obs[sel]-pred[sel]))])
  print(R,title,*['%.6g'%s for s in out])
with open('images.csv','w')as f:
 w=csv.writer(f);w.writerow(['R','small','large','t','tB','center','image','phase','phase_pred','mean']);w.writerows(rows)
