from pathlib import Path
s=Path('rank.py').read_text().split('rows=[score')[0].replace('width=11.39 if float(w)<.4 else 17.52','''z=np.arange(-99,100)
 from scipy.interpolate import CubicSpline
 data=np.load(f'native_{w}_4.npz')
 x0=CubicSpline(data['r'],data['X']-1)(abs(z))
 amp=(np.abs(x0@np.exp(4j*np.pi*np.arange(5)/5))**2).sum(axis=1)
 width=np.sqrt(amp@(z*z)/amp.sum())''')
exec(s)
for f in sorted(glob.glob('fine/g_525d180_*.npz')):
 r=score(f)
 print(f,*[f'{r[key]:.7g}' for key in ['lag','obs','end','mean','worst','offset','sep','peak','energy']])
