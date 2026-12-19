import csv,numpy as np,glob
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
from pathlib import Path
def compare(name):
 style,w,D,v,h,dt,L,T=name.removesuffix('.npz').split('_')
 rn='_'.join(['rest',w,'0','0',h,dt,L,T])+'.npz'
 if not Path(rn).exists():return
 z=np.load(name);r=np.load(rn)
 fn=f'g_700d100_{w}_1_{dt}_1040_0.016_1620_0.npz'
 f=np.load(fn if dt=='0.05' else 'fine/'+fn)
 kp=float(v)/.016
 t=z['t'];x=z['e150'];X,Y=f['W'].T;U,V=f['R'].T;xp=f['x']
 phase=lambda a:np.unwrap(np.angle(a))
 derivative=lambda x:savgol_filter(x,41,3,deriv=1,delta=.5)
 p=cumulative_trapezoid(derivative(xp)**2/2,t,initial=0)*np.gradient(phase(X),t)
 m=(p+((Y+xp*U+.5*xp*xp*V)/X).imag)*kp**2
 proper=cumulative_trapezoid(np.sqrt(1-derivative(x)**2),t,initial=0)
 lag=phase(r['Worigin'])-CubicSpline(t,phase(r['Worigin']))(proper)
 measured=phase(z['We150'])-phase(r['Worigin'])+lag
 residual=measured-m
 rms=np.sqrt(np.mean(residual**2))
 print(w,v,dt,'lag',lag[-1],'max diff',max(abs(residual))/lag[-1],'rms',rms/lag[-1],'trajectory R2',1-np.mean(residual**2)/np.var(measured),'x max err',max(abs(x-kp*xp))/r['width'][0])
for f in sorted(glob.glob('chosen_*.npz')):compare(f)
