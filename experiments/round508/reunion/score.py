from read import *
from cal import predict
def comparison(name):
 prefix='tail_' if name.startswith('tail_') else ''
 style,w,D,v,h,dt,L,T=name.removeprefix(prefix).split('_')
 r=np.load(prefix+'_'.join(['rest',w,'0','0',h,dt,L,T]));d=np.load(name)
 t=d['t'];q=d['Worigin'];p=np.unwrap(np.angle(q));p0=np.unwrap(np.angle(r['Worigin']))
 width=r['width'][0];a=t>=t[-1]-60
 s=CubicSpline(t,p0)
 v=float(v);D=float(D);w=float(w)
 f=sum(z*np.where((t>j*((t[-1]-240)/2))&(t<j*((t[-1]-240)/2)+D),2*np.sin(np.pi*(t-j*((t[-1]-240)/2))/D)**2/D,0) for j,z in enumerate([1,-2,1]))
 g=v*predict(w,50 if '50' in style else 90)[2]/np.sqrt(1-v*v)
 for key in ['track','e150','e100']:
    x=d[key];y=np.unwrap(np.angle(d['W'+key]))
    for m in [41,21,81]:
        u=savgol_filter(x,m,3,deriv=1,delta=.5)
        tau=cumulative_trapezoid(np.sqrt(1-u*u),t,initial=0)
        def slope(a):return np.polyfit(t[a],x[a],1)[0]
        deficit=p0-s(tau)
        obs=p0-p
        e=1-obs/deficit[-1]
        rat=(y-s(tau))/deficit[-1]
        aoff=-g*np.trapezoid(f*x,t)/(2*w)
        yield dict(style=style if T=='840.npz' or prefix else 'clip'+style,w=w,v=v,h=h,dt=dt,T=T.split(".")[0],key=key,m=m,width=width,xend=x[-1],xmax=max(abs(x)),xrel=max(abs(x[a]))/width,separation=max(abs(x))/width,reunionV=slope(a),reunionVmax=max(abs(u[a])),vmax=max(abs(u)),go=slope((t>=120)&(t<=(t[-1]-240)/2)),back=slope((t>=t[-1]/2)&(t<=t[-1]-240)),minAmp=min(abs(q[a]/q[0])),minAll=min(abs(q/q[0])),maxStep=max(abs(np.diff(p))),predicted=deficit[-1],observed=obs[-1],end=e[-1],avg=(1-obs[a]/deficit[a]).mean(),trackEnd=rat[-1],trackAvg=rat[a].mean(),trackMax=max(abs(rat)),scalar=aoff/deficit[-1],E=d['mom'][-1,6]/r['mom'][-1,6]-1)
if __name__=='__main__':
 rows=[r for name in sorted(glob.glob('[lo]*_*.npz')+glob.glob('tail_[lo]*_*.npz')) for r in comparison(name)]
 if rows:
    writer=csv.DictWriter(open('score.csv','w'),fieldnames=rows[0].keys())
    writer.writeheader();writer.writerows(rows)
    for k in ('track','e150','e100'):
        keys='style w v h dt T xend xrel separation reunionV reunionVmax vmax go back minAmp predicted observed end avg trackMax scalar'.split()
        print(k,*keys)
        for r in rows:
            if r['m']==41 and r['key']==k: print(*[f'{r[key]:.5g}' if not isinstance(r[key],str) else r[key] for key in keys])
