from pathlib import Path
import json
spec=json.loads(Path('spectrum.json').read_text())
periods={s:[r['period'] for r in spec if r['site']==s] for s in ['core','sensor']}
s=Path('../../round1639/intervals/remote.py').read_text()
s='periods='+repr(periods)+'\n'+s.replace('for degree in (3,5,8):','for degree in (5,):').replace('basis=np.stack([4800*((t-4800)/4800)**k for k in range(1,degree+1)],axis=2)','angle=2*np.pi*t/periods[site]\n   basis=np.stack([4800*((t-4800)/4800)**k for k in range(1,4)]+[4800*np.sin(angle),4800*np.cos(angle)],axis=2)').replace('np.linspace(0,30,degree)','np.linspace(0,29,degree)')
Path('fitclock.py').write_text(s)
