from pathlib import Path
import csv,numpy as np
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
def audit(name):
 style,w,D,v,h,dt,L,T=name.removesuffix('.npz').split('_')
 if not Path("_".join(["rest",w,"0","0",h,dt,L,T])+".npz").exists():return
 d=np.load(name);r=np.load('_'.join(['rest',w,'0','0',h,dt,L,T])+'.npz')
 t=d['t'];w=float(w);release=round(float(T))-(2100 if T in ('4013','8305') else 120)
 phi=lambda z:np.unwrap(np.angle(z))
 ref=phi(r['Worigin']);obs=phi(d['Worigin']);a=abs(d['Worigin']/r['Worigin']);span=t<=release+120
 pr=CubicSpline(t,ref)
 for key in ['track','e150','e100']:
    for m in [21,41,81]:
        vel=savgol_filter(d[key],m,3,deriv=1,delta=.5)
        tau=cumulative_trapezoid(np.sqrt(1-vel*vel),t,initial=0)
        expected=pr(tau)
        lag=(ref-expected)[span][-1]
        residual=(obs-expected)[span][-1]
        moving=phi(d['W'+key])
        yield dict(style=style,w=w,D=D,v=v,dt=dt,L=L,key=key,m=m,lag=lag,error=residual/lag,peak=max(abs((moving-expected)[span]))/lag,phaseStep=max(abs(np.diff(obs))),minAmp=min(a[span]),finalAmp=min(a[span][-121:]),midAmp=min(abs(d['W'+key][span]/r['Worigin'][span])),signedOffset=d[key][span][-1],energy=d['mom'][span][-1,6]/r['mom'][span][-1,6]-1)
if __name__=='__main__':
 rows=[r for f in sorted(Path().glob('*.npz')) if f.name.split('_')[0] in ['quad','chosen','fresh','allmatch','allwmatch','dipmatch','dipbox'] for r in audit(f.name)]
 wr=csv.DictWriter(open('audit.csv','w'),fieldnames=rows[0].keys());wr.writeheader();wr.writerows(rows)
 for group in sorted(set((r['style'],r['L'],r['v'],r['dt'],'C' if r['w']==.38798 else 'D' if r['w']==.3894 else 'AB') for r in rows)):
    sel=[r for r in rows if (r['style'],r['L'],r['v'],r['dt'],'C' if r['w']==.38798 else 'D' if r['w']==.3894 else 'AB')==group]
    maxfilter=max(np.ptp([r['error'] for r in sel if r['key']==k and r['w']==w]) for w in set(r['w'] for r in sel) for k in ['e150','e100','track'])
    print(*group,'max filter sensitivity pp',round(100*maxfilter,4),'worst error, peak, phase step; min origin, late, track amp',*[round(max(abs(r[k]) for r in sel),6) for k in ['error','peak','phaseStep']],*[round(min(r[k] for r in sel),6) for k in ['minAmp','finalAmp','midAmp']])
