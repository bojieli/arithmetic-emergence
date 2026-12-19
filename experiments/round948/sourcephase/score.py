exec(open('../../round920/swap/score.py').read().split('E=[]')[0])
from pathlib import Path
root=Path('../../round920/swap')
d=240
def rates(z):
 return np.r_[fit(z,d),np.polyfit(np.arange(900,1073),z[900:1073],1)[0]]
def pair(i):
 a=[]
 for q,tag in [('m','mm'),('l','wm')]:
  f=root/'uniform' if not i else Path(str(i))
  p=np.loadtxt(f'{f}_{tag}240_.04_1080_2.txt').reshape(1081,2,3,10)[:,0,1,6]
  b=np.loadtxt(f'../../round860/memory/isolated_{q}200_.04_1080_2.txt').reshape(1081,2,3,10)[:,0,1,6]
  a.append(CubicSpline(b,np.arange(1081),extrapolate=False)(p[:1073]))
 return rates(1e6*(a[0]-a[1]))
def pred(i):
 f=f'wave{i}pilot1.0_0.125.npz' if i else root/'wave1pilot1.0_0.125.npz'
 a=np.load(f)['R'][:,0]
 return np.array([rates(z*1e6) for z in a[1]-a[0]])
p=np.array([pred(i) for i in range(5)])
print('pre post late',p,'mean',p.mean(0))
assert np.ptp(p[:,0],axis=0).max()<1e-7
e=[]
for i in range(5):
 try:m=pair(i)
 except FileNotFoundError:continue
 e.append(p[i,1]-m)
 print(i,'actual,excess',m,e[-1])
if len(e)==5:
 print('mean excess',np.mean(e,0),'range',np.ptp(e,0),'rms change',np.mean((np.array(e)[1:]-e[0])**2,0)**.5)
