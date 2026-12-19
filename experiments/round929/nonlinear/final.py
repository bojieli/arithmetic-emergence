from pathlib import Path
import numpy as np
exec(Path('score.py').read_text().split("print('amp")[0])
print('state radius cut h dt monopole, combined, observed minus combined')
for f in sorted(Path('.').glob('recv*.npz')):
 tag,a,r,cut,h,t=f.stem.split('_')
 if r=='-10':continue
 p=Path(f'{tag}_{a}_-10_{cut}_{h}_{t}.npz')
 if not p.exists():continue
 y=rates(diff(f)-diff(p))
 dp=Path('../../round923/mask')
 dip=rates(diff(dp/f'{r}forecast_{tag[4:]}_200_1.0_0.125.npz')-diff(dp/f'-10forecast_{tag[4:]}_200_1.0_0.125.npz'))
 obs=np.array([float(l.split()[4]) for l in Path('../../round927/parity/compare.txt').read_text().splitlines() if l.startswith(f'{tag[4]} 200 {r} ')])
 print(tag,r,cut,h,t,*np.round([*y,*(y+dip),*(obs-y-dip)],6))
