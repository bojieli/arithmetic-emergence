import numpy as np
from pathlib import Path
def diff(file):
 x=np.load(file)['x']
 return (x[1,0]-x[0,0])*1e6
def rates(y):return np.array([np.polyfit(np.arange(j,721),y[j:721],1)[0] for j in [480,600]])
print('amp radius cut h dt  normalized monopole change     correction vs R927 baseline    normalized combined')
for f in sorted(Path('.').glob('finite*.npz')):
 amp,r,code,c,d,h,t=f.stem.split('_')
 if r=='-10':continue
 a=float(amp[6:])
 p=Path(str(f).replace('_'+r+'_0_','_-10_0_'))
 if not p.exists():continue
 pre=Path('../../round927/parity')
 rr=rates((diff(f)-diff(p))/a)
 base=rates(diff(pre/f'mask{r}_0_0_200_1.0_0.125.npz')-diff(Path('../../round906/scatter/forecast_200_1.0_0.125.npz')))
 dp=Path('../../round923/mask')
 dip=rates(diff(dp/f'{r}forecast_mixed_200_1.0_0.125.npz')-diff(dp/'-10forecast_mixed_200_1.0_0.125.npz'))
 print(a,r,c,h,t,*np.round([*rr,*(rr-base),*(rr+dip)],6))
