from analysis import *
from scipy.interpolate import CubicSpline
def calc(tag,h=.5,d=.04,name='main'):
 j,e=load(tag,h,d,name)
 v=np.linspace(0,1,3001)
 a=CubicSpline(np.arange(1,len(e)+1)*.4,e[:,:,2])
 t=525 if name=='later' else 225
 pred=np.array([1e6*20/w**2*simpson(a(v*w+t)*(1-6*v+6*v*v)[:,None],x=v,axis=0) for w in [150,300,450,600]])
 return np.stack([j[:,:,0],pred],axis=0)
for name in ['main','trim','loaded','later']:
 print('mode',name)
 x=np.array([calc(tag,name=name) for tag in tags])
 if name=='main':
  y=np.array([calc(tag,d=.02) for tag in tags])
  a=np.array([calc(tag,h=1.) for tag in tags])
  for key,z in [('time change',x-y),('spatial change',x-a)]:
   print(key,'R80,96,total',np.max(abs(z[:,0].cumsum(-1)[:,:,[5,6,-1]]),axis=(0,1)))
  x=(4*y-x)/3
 g=x[:,0].sum(axis=-1)
 for R in [64,80,96,120,160,9999]:
  a=x[:,:,:,:cuts.index(R)+1].sum(axis=-1)
  def stats(q):return np.round([np.sqrt(np.mean(q*q)),abs(q).max()],4)
  print(R,'rms/max exterior, predictor error, predictor vs global',stats(a[:,0]-g),stats(a[:,0]-a[:,1]),stats(a[:,1]-g))
  if R in [80,9999]:
   for tag,y in zip(tags,a):print(tag,'J and predicted',y.round(3).flatten())
print('Divergence check')
for tag in tags:
 def surf(dt):
  x=np.load(f'surfmain_{tag}_0.5_{dt}.npz')['q']
  x[:,:,:6]=np.cumsum(x[:,:,:6],axis=1)
  return x
 if not Path(f'surfmain_{tag}_0.5_0.02.npz').exists():continue
 for label,q in [('coarse',surf(.04)),('fine',surf(.02)),('ext',(4*surf(.02)-surf(.04))/3)]:
  err=q[:,:,3]-q[:,:,0]-q[:,:,4:8].sum(-1)
  print(tag,label,'max err at radii 36..220',np.max(abs(err[:,2:10]),0).round(5))
  if label=='ext':print(tag,'R80 width 150 S J exch1 exch2 bd1 bd2',q[0,5,[3,0,4,5,6,7]].round(4))
