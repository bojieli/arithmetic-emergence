import sys
sys.path.insert(0,'../../round1186/shape')
from predict import *
from scipy.special import eval_legendre
from early import Z,estimate
root=Path('../../round1186/shape')
def signal(file):
 return np.load(file)['q']
def score(file):
 r,K,L=map(int,file.stem.split('-'))
 q=signal(file);p=PchipInterpolator(t,phase(q))(tau)
 row=estimate_rates(K,str(file),p);row.update(run=r,L=L,minstep=min(np.angle(q[:-1]/q[1:])),amp=min(abs(q[2000:]))/abs(q[0]))
 if r==1185:
  base=np.load(root/f'{K}-rest.npy')
  print('isotropic',file,max(abs(q-base)),max(abs(phase(q)-phase(base))))
  assert max(abs(phase(q)-phase(base)))<1e-5
 return row
def comoving(file):
 r,K,L=map(int,file.stem.split('-'))
 d=np.load(root/f'{r}-{K}.npz')['q4']
 y=np.load(file)['radial']
 R=np.sqrt(100+Z**2);x=1.5*R;i=np.floor(x).astype(int);u=x-i
 z=sum(y[:,:,i+h]*np.prod([(u-j)/(h-j) for j in range(-3,5) if h!=j],axis=0) for h in range(-3,5))
 out=(z*eval_legendre(np.arange(0,L+1,2)[:,None],Z/R)[None,:,:]).sum(1)/R
 rows=[]
 for j,age in enumerate((200,320,480)):
  b=out[j];a=d[j]
  rows.append(dict(run=r,K=K,L=L,age=age,amp_rel=np.linalg.norm(abs(a)-abs(b))/np.linalg.norm(abs(a)),axial=estimate(b)['axis'],obs=estimate(a)['axis'],width=estimate(b)['width'],obswidth=estimate(a)['width']))
 return rows
def residual(file):
 r,K,L=map(int,file.stem.split('-'))
 folder,tag=('light','axial') if K==1 else ('heavy','heavy')
 obs=field(f'{r}/{folder}',tag,K)
 q=signal(file)
 y=PchipInterpolator(t,phase(q))(tau);p=phase(obs)
 base,F=init(K)
 def delta(a,b):
  d=F(a)-F(b);row=scan(tau+d,tau,1000)
  sq=0.
  for i in range(2000,8001-1119):
   j=i+1119;w=1.e6*(d[j:]-d[i])/(tau[j:]-tau[i]);sq+=w@w
  return row['worst'],np.sqrt(sq/row['n'])
 z,e=delta(p,y)
 compare=Path(f'{r}-{K}-2.npz')
 d,w=delta(y,PchipInterpolator(t,phase(signal(compare)))(tau))
 amp=np.interp(tau[2000:],t,abs(q))
 return dict(run=r,K=K,L=L,worst=z,rms=e,modeworst=d,moderms=w,amprms=np.linalg.norm(abs(obs[2000:])-amp)/np.linalg.norm(amp),obs_min_step=min(np.diff(p)),obs_minamp=min(abs(obs[2000:]))/abs(obs[0]))
if __name__=='__main__':
 files=sorted(Path('.').glob('11??-?-?.npz'))
 rows=[score(f) for f in files];write('forecast',rows)
 for row in rows:print(row['code'],*[round(float(row[k]),5) for k in ('peak','matched','whole','minstep','amp')],row['i'],row['j'])
 if '--actual' in sys.argv:
  usable=[f for f in files if (root/(f.stem[:-2]+'.npz')).exists()]
  write('early',[row for f in usable for row in comoving(f)])
  write('errors',[residual(f) for f in usable])
