import numpy as np
from pathlib import Path
def norm(x):return np.sqrt(np.mean(abs(x)**2))
for f in sorted(Path('data').glob('w*.npz')):
 tag,D,j,kind,h,dt,T=f.stem.split('_')
 a=np.load(f)
 w=a['l0_64']
 y=a['l2_64']/w
 ae=(a['axis']-a['eq'])/w
 t=np.arange(400,1101)
 print(f,'center',a['check'],'angle',np.max(abs(y-a['l2_32']/a['l0_32'])))
 print('RMS multipoles',*[norm(a[f'l{l}_64'][t]/w[t]) for l in (2,4,6)])
 if kind=='uniform':continue
 path=Path(f'../../../round511/tide/pred_{D}_2_0.05_2.npz') if D=='300' else Path('../../../round511/tide/pred_C_220_2_0.05_2.npz')
 if not path.exists():continue
 pred=np.load(path)['ratio']
 z=y[t];q=pred[t]
 print('rms relative vs prediction, complex normalized dot')
 for r in range(3):
    print(20*(r+1),norm(z[:,r]-q[:,r])/norm(q[:,r]),(np.vdot(z[:,r],q[:,r])/np.linalg.norm(q[:,r])/np.linalg.norm(z[:,r])).real)
 print('combined',norm(z-q)/norm(q),'axis',norm(ae[t]/1.5-q)/norm(q))
 for tick in (400,800,1000):
    print(tick,'obs',y[tick],'axis diff',ae[tick])
