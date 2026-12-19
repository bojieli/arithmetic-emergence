from run import *
import csv
parent=Path('../../round496/freefall')
def native_charge(w):
 d=np.load(f'../../round466/native/native_{w}_4.npz')
 sl=slice(480,721)
 return -np.mean(d['r'][sl]*(d['X'][sl]-1).mean((1,2)))
charges=dict(a=native_charge(.394591845),b=native_charge(.407),**{k:v[1] for k,v in profiles.items()})
def evaluate(job,side,width):
 p,D,j,kind,h,dt,T=job
 native=p[0] in 'ab'
 sign=1-2*side
 if native:
    path=parent/'compact'/Path(name(job)).stem
    own=np.load(str(path)+f'_{side}.npz')
    partner=np.load(str(path)+f'_{1-side}.npz')
    x,v,phi,amp,grad,rest=map(own.get,['x','v','phi','amp','gradient','rest'])
    y,u=partner['x'],partner['v']
    amp=float(amp)
 else:
    data=np.load(name(job))
    rest=np.load(name((p[side]*2,0,0,'rest',h,dt,T)))['phi']
    x,v,phi,grad=data[f'obs{width}_{-sign}']
    amp=float(data[f'amp{width}_{-sign}'])
    y,u=data[f'obs{width}_{sign}'][:2]
 assert np.max(abs(np.diff(phi)))<.6 and np.max(abs(np.diff(rest)))<.6
 t=np.arange(T+1)
 tr=t.copy()
 for _ in range(15):
    tr=t-abs(x-np.interp(tr,t,y))
 beta=-sign*np.interp(tr,t,u)
 A=charges[p[1-side]]
 S=A/abs(x-y);R=A*np.sqrt(1-beta**2)/((1-beta)*(t-tr))
 for lo,hi in [(450,600),(700,900),(900,1100),(700,1100)]:
    g=slice(lo,hi+1);assert tr[lo]>=0
    weights=t[g]-t[g].mean();weights/=weights@weights
    slope=lambda z:weights@z[g]
    integ=lambda z:slope(cumulative_trapezoid(z,t,initial=0))
    w=slope(rest)
    obs=slope(phi-rest)/w;G=integ(-R);K=integ((1-R)*(np.sqrt(1-v*v)-1))
    boost=-(1-R)*w*v/np.sqrt(1-v*v)
    a_pred=sign*A/abs(x-y)**2
    yield dict(rule='native' if native else 'abelian',p=p,D=D,j=j,kind=kind,h=h,dt=dt,width=width,side=side,start=lo,end=hi,amp=amp,w=w,minimum=min(abs(x-y)[g]),disp=x[-1]-x[0],vmax=max(abs(v)),obs=obs,inst=integ(-S),G=G,K=K,res=obs-G-K,ratio=(obs-G)/K,gradient=grad[g]@boost[g]/(boost[g]@boost[g]),accel=slope(v)/integ(a_pred),deltaX=sign*(x[hi]-x[lo]))
def native_jobs():
 for D in (220,260):
    for p in ['aa','ab','bb']:yield (p,D,0,'pair',2,.05,1100)
def analyze(cases):
 rows=[];errs=[]
 r496=list(csv.DictReader(open(parent/'retarded.csv')))
 for job in cases:
    if job[3]=='rest':continue
    native=job[0][0] in 'ab'
    if not native and not Path(name(job)).exists():continue
    for width in ([40] if native else [40,30,50]):
        for side in range(2):
            for row in evaluate(job,side,width):
                rows.append(row)
                if native:
                    ref,=[r for r in r496 if all(str(row[k])==r[k] for k in ('p','D','j','kind','h','dt','width','side','start','end')) and r['T']=='1100']
                    errs.append(abs(row['ratio']-float(ref['ratio'])))
                if row['start']==900 and width==40 and (side==0 or job[0][0]!=job[0][1]):
                    print(*job[:6],side,*[f'{row[k]*scale:.6g}' for k,scale in zip(('obs','G','K','res','ratio','gradient','accel','amp'),(1e6,1e6,1e6,1e6,1,1,1,1))])
 if errs:print('native ratio check',max(errs),len(errs))
 with open('rates.csv','w') as fp:
    out=csv.DictWriter(fp,fieldnames=rows[0]);out.writeheader();out.writerows(rows)
from fine import fine
if __name__=="__main__":analyze([*native_jobs(),*jobs(),*fine()])
