from measure import *
import csv,glob
def score(file,track='e150'):
 style,w,D,v,h,dt,L,T=file.removesuffix('.npz').split('_')
 z=np.load(file)
 r=np.load('_'.join(['rest',w,D,'0',h,dt,L,T])+'.npz')
 if style=='rest':return
 t=z['t'];x=z[track];width=r['width'][0]
 vel=savgol_filter(x,41,3,deriv=1,delta=.5)
 assert max(abs(vel))<1
 tau=cumulative_trapezoid(np.sqrt(1-vel**2),t,initial=0)
 phi=lambda z:np.unwrap(np.angle(z))
 ref=phi(r['Worigin']);pred=CubicSpline(t,ref)(tau);lag=ref-pred
 err=phi(z['W'+track])-pred
 e0=phi(z['Worigin'])-pred
 a=abs(z['W'+track]/r['Worigin'])-1
 release=t[-1]-2100
 slope,slow,fast,noise=amplitudes(float(w),t,a,release)
 drift,ps,pf,pnoise=amplitudes(float(w),t,err,release)
 for horizon in [120,2100]:
    k=int((release+horizon)*2)
    q=slice(k-120,k+1)
    yield dict(style=style,w=w,v=v,h=h,dt=dt,L=L,track=track,horizon=horizon,slow=slow,fast=fast,noise=noise,drift=drift,ps=ps,pf=pf,pnoise=pnoise,pred=lag[k],obs=ref[k]-phi(z['Worigin'])[k],end=e0[k]/lag[k],mean=np.mean(e0[q]/lag[q]),moving=err[k]/lag[k],worst=max(abs(err[:k+1]))/lag[k],peak=max(abs(vel)),final=max(abs(vel[q])),sep=max(abs(x[:int(2*release)]))/width,offset=max(abs(x[q]))/width,amp=min(abs(z['Worigin'][q]/r['Worigin'][0])),width=width,rest=ref[k]-float(w)*t[k],energy=z['mom'][k,6]/r['mom'][k,6]-1)
if __name__=='__main__':
 rows=[r for name in sorted(glob.glob('*_80_*npz')) for track in ['e150','e100','track'] for r in score(name,track)]
 if rows:
    csvfile=open('score.csv','w')
    wr=csv.DictWriter(csvfile,fieldnames=rows[0].keys());wr.writeheader();wr.writerows(rows)
    keys='style w v dt L horizon slow fast noise drift ps pf pred end mean moving worst peak final sep offset amp energy'.split()
    print(*keys)
    for r in rows:
        if r['track']=='e150':print(*[f'{r[k]:.4g}' if isinstance(r[k],float) else r[k] for k in keys])
