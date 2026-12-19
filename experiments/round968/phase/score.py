import os
from pathlib import Path
cwd=Path.cwd()
os.chdir('../../round948/sourcephase')
exec(Path('score.py').read_text().split('p=np.array([pred')[0])
linear=np.array([pred(i)[1] for i in range(5)])
def sample(i):
 def read(q):return np.load(cwd/f'{i}_{q}m240_80_1.0_0.125.npz')['x'][1]
 return rates(1e6*(read('m')-read('w')))
s=np.array([sample(i) for i in range(5)])
print('sampling, mean',s,s.mean(0))
for q in 'mw':
 f=f'{q}m240_80_1.0_0.125.npz'
 assert np.allclose(np.load(cwd/('0_'+f))['x'],np.load('../../round960/doppler/'+f)['x'],rtol=1e-8,atol=1e-10)
center=lambda a:a-a.mean(0)
rms=lambda a:(a**2).mean(0)**.5
for a in [linear,linear+s]:
 print('centered predictions pre post late',center(a),'amplitude',rms(center(a)))
if not (cwd/'freeze.sha256').exists():raise SystemExit
y=center(np.array([pair(i) for i in range(5)]))
print('observed',y,'amplitude',rms(y))
for a in [linear,linear+s]:
 b=center(a)
 print('RMS error',rms(b-y),'correlation',(b*y).mean(0)/(rms(b)*rms(y)))
