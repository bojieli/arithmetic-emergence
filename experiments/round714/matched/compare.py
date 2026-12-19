from step import *
rows=values();dt=.05
def direct(p,name):
 a=np.load(p)[name][:,:,0]
 return 1e12*np.log(a[-1]/a[0])/((len(a)-1)*1e4)
for key in 'bcd':
 f=f'drift_{key}_.05.npz'
 p=Path('../../round707/bracket')/f
 if not (p.exists() and Path(f).exists()):continue
 t=np.array([rows[key,dt][i][2] for i in [1,2]])*1e12
 print(key,'target',t)
 for w in range(120000,320001,40000):
  name='x'+str(w)
  a=direct(p,name);b=direct(f,name)
  print(key,w,'R707',a.round(4),'R714',b.round(4),'residual fraction',np.round(abs((b-t)/(a-t)),4),'error %',np.round(100*(b/t-1),4),'ratio',round(b[1]/b[0],5))
def cross(q):
 return np.interp(0,np.log(q),[targets[key][0] for key in 'bc']) if q[0]<1<q[1] else np.nan
def rate(q):return q[1]/q[0]
if Path('drift_b_.05.npz').exists() and Path('drift_c_.05.npz').exists():
 for w in range(120000,320001,40000):
  q=[rate(direct(f'drift_{k}_.05.npz','x'+str(w))) for k in 'bc']
  print(w,'cross',cross(q))
 print('expected',cross([rows[k,dt][2][2]/rows[k,dt][1][2] for k in 'bc']))
 print('linear envelope',cross([rate(np.load(f'fit_{k}_.05.npz')['w100000_500000_1'][:,0].real) for k in 'bc']))
