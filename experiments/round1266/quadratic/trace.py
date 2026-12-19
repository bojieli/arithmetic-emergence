from run import *
from scipy.interpolate import PchipInterpolator
s=Path('../../round1254/echo/score.py').read_text()
exec(s[s.index('def signal('):s.index('def residual(')])
ref=np.load('../../round1263/blind/data/1_full_0.5_0_0.npz')['q']
for k in cases:
 r=np.load(path((1,'full',.5,k,1)))['q']
 t=r['t'];T=t+delay(t,k)
 p=signal(r,'a','positive')[0];q=signal(ref,'a','positive')[0]
 actual=(PchipInterpolator(q,ref['t'])(p)-T)[t>=1200]
 a,b=np.load(f'forecast_{k}_0.5.npy')[:,:,0]
 print(k,actual.min(),actual.max(),(a+b).min(),(a+b).max())
 np.savetxt(k+'.csv',np.c_[t[t>=1200],actual,a,a+b],delimiter=',',header='time,measured,linear,quadratic',comments='')
