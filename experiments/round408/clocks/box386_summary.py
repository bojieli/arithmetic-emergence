import sys,json,numpy as np
from pathlib import Path
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
t=np.arange(421)
def rate(x):return np.polyfit(t[210:],x[210:],1)[0]
def phase(a):return -np.unwrap(np.angle(a[:,69]+1j*a[:,70]))
d=Path(sys.argv[1])
print('species N amp dt target speed(energy centre) ratio historyResidual(pp) | rest-vs-move compact')
for p in sorted(d.glob('n700_s*_v*_*.json')):
    m=json.loads(p.read_text());tg=m['target']
    if not tg:continue
    if abs(m['speed']-tg)>2e-5:continue
    nm=p.stem
    for n in (700,540):
        q=d/(nm.replace('n700',f'n{n}')+'.json')
        if not q.exists():continue
        rest=d/(nm.split('_v')[0].replace('n700',f'n{n}')+'_v0_0.dat')
        if not rest.exists():continue
        z=np.loadtxt(q.with_suffix('.dat'));b=np.loadtxt(rest)
        x=z[:,63]/z[:,11];v=np.diff(savgol_filter(x,31,2));tau=np.r_[0,np.cumsum(np.sqrt(1-v*v))]
        pred=CubicSpline(t,phase(b))(tau)
        res=rate(phase(z)-pred)/rate(phase(b))
        print(nm.split('_')[1],n,nm.split('_')[2],nm.split('_')[3],tg,'%.6f'%rate(x),'%.5f'%(rate(phase(z))/rate(phase(b))),'%.3f'%(100*res))
