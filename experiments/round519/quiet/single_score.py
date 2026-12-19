from score import *
from fit import fit
def single(name):
 style,w,D,v,h,dt,L,T=name.removesuffix('.npz').split('_')
 if style in ['quiet','control','weak','multi','other','rest','dipbox','fresh','chosen']:return
 z=np.load(name);r=np.load('_'.join(['rest',w,'0','0',h,dt,L,T])+'.npz')
 t=z['t'];width=z['width'][0]
 release=t[-1]-(120 if T=='6325' else 2100)
 for key in ['e150','track','e100']:
    x=z[key];vel=savgol_filter(x,41,3,deriv=1,delta=.5)
    tau=cumulative_trapezoid(np.sqrt(1-vel*vel),t,initial=0)
    ref=np.unwrap(np.angle(r['Worigin']));pred=CubicSpline(t,ref)(tau)
    p0=np.unwrap(np.angle(z['Worigin']));p=np.unwrap(np.angle(z['W'+key]))
    a=abs(z['W'+key]/r['Worigin'])-1
    _,slow,fast,noise=amplitudes(float(w),t,a,release) if T!='6325' else [np.nan]*4
    drift,ps,pf,pnoise=amplitudes(float(w),t,p-pred,release) if T!='6325' else [np.nan]*4
    dip=z['peak']-z['e150'];b=t>=release+100
    qdip=np.std(dip[b]);qs=np.std(a[b])
    for horizon in ([120,2100] if T!='6325' else [120]):
        i=round((release+horizon)*2);q=slice(i-120,i+1)
        lag=ref-pred;deficit=lag[i]
        yield dict(style=style,w=w,v=v,dt=dt,L=L,T=T,key=key,horizon=horizon,deficit=deficit,obs=ref[i]-p0[i],end=(p0[i]-pred[i])/deficit,mean=np.mean((p0[q]-pred[q])/lag[q]),moving=(p[i]-pred[i])/deficit,worst=max(abs((p-pred)[:i+1]))/deficit,sep=max(abs(x[:round(2*release)]))/width,offset=max(abs(x[q]))/width,final=max(abs(vel[q])),vmax=max(abs(vel)),amp=min(abs(z['Worigin'][q]/r['Worigin'][0])),slow=slow,fast=fast,noise=noise,drift=drift,ps=ps,pf=pf,pnoise=pnoise,qdip=qdip,qs=qs,E=z['mom'][i,6]/r['mom'][i,6]-1)
if __name__=='__main__':
 rows=[r for name in sorted(glob.glob('[ad]*_1_0.*_*.npz')) for r in single(name)]
 if rows:
    csvfile=open('single.csv','w')
    wr=csv.DictWriter(csvfile,fieldnames=rows[0].keys());wr.writeheader();wr.writerows(rows)
    keys='style w v dt L T horizon deficit end mean moving worst sep offset final vmax slow fast qdip drift'.split()
    print(*keys)
    for row in rows:
        if row['key']=='e150':print(*[f'{row[k]:.4g}' if isinstance(row[k],float) else row[k] for k in keys])
