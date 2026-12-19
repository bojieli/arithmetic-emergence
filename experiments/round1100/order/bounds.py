import numpy as np,csv
from pathlib import Path
from reader import Calibration
vdir=Path('vectors');old=Path('../../round1092/persistence/stable')
cal={p.name:Calibration(np.load(p)['w']) for p in vdir.glob('*_rest_*npz')}
f0={f:float(np.load(f'../../round494/moving/{f}.npz')['w']) for f in ['pure','mixed','weak']}
rows=[]
def dp(angle,a,b):
 lo=np.zeros(b+1);hi=np.zeros(b+1)
 for j in range(a+1,b+1):
  sl=slice(max(j-12,a),j)
  step=angle[j,:j-sl.start][::-1]
  lo[j]=(lo[sl]+step).min()
  hi[j]=(hi[sl]+step).max()
 return lo[b],hi[b]
for p in sorted(vdir.glob('*_900_*.npz')):
 f,m,c,_,h,dt=p.stem.split('_')
 w=np.load(p)['w'];amp=np.linalg.norm(w,axis=1)
 u=w/amp[:,None];z=u@u[0].conj()
 cp=np.r_[0,np.cumsum(np.angle(z[1:]*z[:-1].conj())%(2*np.pi))]
 ang=np.zeros((len(w),12))
 maxgap=0;mincorr=1.;minphase=1e6
 for d in range(1,25):
  inc=cp[d:]-cp[:-d]
  if np.max(inc)>=2*np.pi:break
  maxgap=d
  if d<=12:
   minphase=min(minphase,np.min(inc),np.min(2*np.pi-inc))
   a=np.sum(u[:-d].conj()*u[d:],axis=1)
   mincorr=min(mincorr,np.min(abs(a)))
   ang[d:,d-1]=np.angle(a)%(2*np.pi)
 assert maxgap>=12
 x0,x1=dp(ang,0,200);y0,y1=dp(ang,200,880)
 x=ang[1:201,0].sum();y=ang[201:,0].sum()
 assert x0<=x+1e-8 and x<=x1+1e-8 and y0<=y+1e-8 and y<=y1+1e-8
 track=np.load(old/p.name)['track'][0]
 target=np.sqrt(1.-np.diff(track[200:])**2).sum()
 for label,key in [('fixed',f'{f}_rest_A_900_1.25_0.05.npz'),('matched',f'{f}_rest_{c}_900_{h}_{dt}.npz')]:
  R=cal[key]
  lower=R(x0+y0)-R(x1);upper=R(x1+y1)-R(x0)
  nom=R(x+y)-R(x)
  ppm=lambda t:(t/target-1)*1e6
  assert lower<=nom+1.e-8 and nom<=upper+1.e-8
  rows.append(dict(f=f,c=c,m=m,h=h,dt=dt,ref=label,amp=amp[200:].min()/amp[0],ov=mincorr,proj=min(abs(z)),margin=minphase,maxgap=maxgap,lo=ppm(lower),hi=ppm(upper),nom=ppm(nom),shift=1e6*max(upper-nom,nom-lower)/target,extra=int(x1+y1>R.x[-1]+1e-9),w=f0[f],inputppm=ppm((cp[-1]-cp[200])/f0[f])))
with open('bounds.csv','w') as g:
 q=csv.DictWriter(g,fieldnames=rows[0]);q.writeheader();q.writerows(rows)
for c in 'ABCDE':
 for m in ['motion','rest']:
  rs=[r for r in rows if r['m']==m and r['c']==c and r['ref']=='fixed']
  print(c,m,'range',min(r['lo'] for r in rs),max(r['hi'] for r in rs),'max shift',max(r['shift'] for r in rs),'min amp, overlap, projection, margin and maxgap',*[min(r[k] for r in rs) for k in ['amp','ov','proj','margin','maxgap']])
for r in rows:
 if r['m']=='motion' and r['ref']=='fixed':
  print(r['f'],r['c'],r['h'],r['dt'],*[round(r[k],3) for k in ('nom','lo','hi','inputppm','maxgap')])
