import numpy as np, glob, csv
from pathlib import Path
def phase(signal):
 return np.unwrap(np.angle(signal))
def compare(file):
 prefix='tail_' if file.startswith('tail_') else ''
 _,w,S,h,dt=file.removeprefix(prefix).removesuffix('.npz').split('_')
 S=int(S);T=2*S+240
 s=np.load(file)
 def name(tag,D='120',v='0.02'):return f'{prefix}{tag}_{w}_{D}_{v}_{h}_{dt}_{T+60}_{T}.npz'
 if not prefix and S==450:return
 if not Path(name('rest','0','0')).exists():return
 rest=phase(np.load(name('rest','0','0'))['Worigin'])
 p0=phase(s['0_90'])
 for v,key,c,R in [('0.02','lab','open',90),('0.02','lab','local',90),('0.02','lab50','loc50',50),('0.04','lab','local',90)]:
    if not all(Path(name(tag,v=v)).exists() for tag in [key,c]):continue
    lab=np.load(name(key,v=v));sub=np.load(name(c,v=v))
    gain=phase(lab['Worigin'])-phase(sub['Worigin'])
    if 'positive_0.02_90' not in s.files:continue
    pred=phase(s[f'positive_{v}_{R}'])-p0
    lin=2*(phase(s[f'positive_{.02/np.sqrt(2)}_90'])-p0)
    moving=phase(lab['Wtrack'])-phase(sub['Wtrack'])
    yield dict(w=w,S=S,h=h,dt=dt,v=v,c=c,obs=gain[-1],pred=pred[-1],end=(pred[-1]-gain[-1])/gain[-1],maxerr=max(abs(pred-gain))/gain[-1],moving=max(abs(pred-moving))/gain[-1],rest=max(abs(p0-rest)),nonlinear=(1-lin[-1]/pred[-1]) if v=='0.02' and R==90 else np.nan)
if __name__=='__main__':
 rows=[r for f in sorted(glob.glob('scalar_*.npz')+glob.glob('tail_scalar_*.npz')) for r in compare(f)]
 if rows:
    wr=csv.DictWriter(open('control.csv','w'),fieldnames=rows[0].keys());wr.writeheader();wr.writerows(rows)
    print(*rows[0].keys())
    for r in rows:print(*[f'{x:.6g}' if isinstance(x,float) else x for x in r.values()])
