from measure import *
import numpy as np,glob,csv
def compare(file):
 style,w,D,v,h,dt,L,T=file.removesuffix('.npz').split('_')
 if not Path("_".join(["rest",w,"0","0",h,dt,L,T])+".npz").exists():return
 d=np.load(file);t=d['t'];r=np.load('_'.join(['rest',w,'0','0',h,dt,L,T])+'.npz')
 code='new620' if style=='fresh' else '525d180' if style=='quad' else open('selected.txt').read().strip()
 p=np.load(glob.glob(('fine/' if style=='quad' else '')+f'[pg]_{code}_{w}_1_0.05_*_0.npz')[0])
 tf=np.arange(len(p['x']))*.5
 kp=float(v)/(.012 if style=='fresh' else .016)
 assert len(t)==len(tf)
 xp=p['x']*kp
 up=savgol_filter(xp,41,3,deriv=1,delta=.5)
 X,Y=p['W'].T
 lagp=cumulative_trapezoid(up**2/2,t,initial=0)*np.gradient(np.unwrap(np.angle(X)),t)
 dp=-(Y/X).imag*kp**2
 phase=lambda z:np.unwrap(np.angle(z))
 f0=phase(r['Worigin']);act=f0-phase(d['Worigin'])
 for key in ['e150','e100','track']:
    x=d[key];u=savgol_filter(x,41,3,deriv=1,delta=.5)
    tau=cumulative_trapezoid(np.sqrt(1-u*u),t,initial=0)
    lag=f0-CubicSpline(t,f0)(tau)
    motion=phase(d['W'+key])-f0+lag
    amp=min(abs(d['Worigin'][-121:]/r['Worigin'][0]))
    width=d['width'][0]
    y=lag-act
    yield dict(style=style,code=code,w=w,v=v,dt=dt,key=key,lag=lag[-1],predlag=lagp[-1],actual=act[-1],pred=dp[-1],relative=(dp[-1]-act[-1])/lag[-1],endpoint=y[-1]/lag[-1],expected=1-dp[-1]/lagp[-1],average=np.mean(y[-121:]/lag[-121:]),maxerr=max(abs(motion))/lag[-1],motion=motion[-1]/lag[-1],xrms=np.std(x-xp)/width,bias=np.mean(x-xp)/width,rms=np.sqrt(np.mean((x-xp)**2))/width,sep=max(abs(x))/width,returnErr=max(abs(x[-121:]))/width,speed=max(abs(u[-121:])),peak=max(abs(u)),amp=amp)
rows=[r for name in sorted(glob.glob('fresh_*.npz')+glob.glob('chosen_*.npz')+glob.glob('quad_*.npz')) for r in compare(name)]
if rows:
 wr=csv.DictWriter(open('validation.csv','w'),fieldnames=rows[0].keys());wr.writeheader();wr.writerows(rows);print(*rows[0].keys())
 for r in rows:
    if r['key']=='e150':print(*[f'{x:.6g}' if isinstance(x,float) else x for x in r.values()])
