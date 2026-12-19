from pathlib import Path
import numpy as np,json,sys
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
t=np.arange(421)
def rate(a):return np.polyfit(t[210:],a[210:],1)[0]
def center(a,j):return a[:,j] if j else a[:,63]/a[:,11]
def check(a,j):
 start=j+3 if j else 65
 A=a[:,31]
 width=np.sqrt(a[:,42]/A-((a[:,58:61]/A[:,None])**2).sum(1))
 ok=(width[-1]/width[0]<1.5 and a[-1,start+3]/a[0,11]>.8 and max(abs(np.diff(center(a,j))))<1 and max(abs(np.diff(center(a,0))))<1)
 return ok and (not j or max(abs(a[:,j+1]))<1.e-4)
def history(a,b,j):
 k=j+7 if j else 69
 v=center(a,j)
 out=[]
 for width in [31,15,61]:
    x=np.diff(savgol_filter(v,width,2))
    if max(abs(x))>=1:return [np.nan]*3
    tau=np.r_[0,np.cumsum(np.sqrt(1-x*x))]
    for col in [k,k+2,k+4]:
        phases=[]
        for z in [a,b]:
            u=z[:,col]+1j*z[:,col+1]
            phi=-np.unwrap(np.angle(u))
            if min(abs(u))<1e-6*abs(u[0]) or max(abs(np.diff(phi)))>=3:return [np.nan]*3
            phases.append(phi)
        y,p=phases
        out.append(rate(y-CubicSpline(t,p)(tau))/rate(p))
 return [out[0],min(out),max(out)]
print('name matched valid40 v40 main min9 max9 valid30 v30 main min9 max9 validGlobal vGlobal main min9 max9')
for folder in sys.argv[1:]:
 for path in sorted(Path(folder).glob('*.json')):
    meta=json.loads(path.read_text())
    if not meta['target']:continue
    a=np.loadtxt(path.with_suffix('.dat'))
    p=path.with_name(path.stem.split('_v')[0]+'_v0_0.json')
    b=np.loadtxt(p.with_suffix('.dat'))
    args=json.loads(p.read_text())['args']
    assert args[:12]==meta['args'][:12] and args[12]==0
    row=[]
    for j in [82,102,0]:
        h=history(a,b,j)
        row.extend([int(check(a,j) and check(b,j) and np.isfinite(h).all()),rate(center(a,j)),*h])
    assert abs(meta['speed']-row[1])<1e-10
    print(path.stem,int(abs(meta['speed']-meta['target'])<2e-5),*('%.8g'%v for v in row))
