from score import *
from scipy.interpolate import CubicSpline
folder=Path('../../round945/impulse')
print('tag R epsilon observed v/eps rate residual, predicted, differences')
for tag,q in zip(['weak','mixed','pure'],'lmp'):
 for epsilon,law in [(.004,'low'),(.008,'high')]:
  rec=folder/f'{law}_{q}200_.04_720_2.txt'
  if not rec.exists():print('pending',tag,law);continue
  x=np.loadtxt(rec).reshape(721,2,3,10)[:,0]
  ref=np.loadtxt(f'../../round{"863/third" if q=="p" else "860/memory"}/isolated_{q}200_.04_1080_2.txt').reshape(1081,2,3,10)[:,0]
  rows0=list(rows(Path('high')/f'{tag}_0.5_0.0625_720.npz'))
  for j in [1,0,2]:
   a=x[:,j];b=ref[:,j];u=np.arange(480,681)
   v,y=np.polyfit(u,np.c_[demod(a[:,3]/.712768189823743,a[:,6])[0][u],1.e6*(CubicSpline(b[:,6],np.arange(1081))(a[u,6])-u)],1)[0]
   r=rows0[8*j]
   p=np.array([r['v'],r[law+'_rate'],r[law+'_err']])
   obs=np.array([v/epsilon,y,y-1e6*(np.sqrt(1-v*v)-1)])
   print(tag,r['R'],epsilon,*np.round(np.r_[obs,p,obs-p],7))
