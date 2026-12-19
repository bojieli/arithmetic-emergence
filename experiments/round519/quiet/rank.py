import numpy as np,csv,glob
from scipy.signal import savgol_filter
from scipy.integrate import cumulative_trapezoid
def score(name):
 _,p,w,h,dt,L,v,T,m=name[:-4].split('_')
 b=np.load(name)
 X,Y=b['W'].T;U,V=b['R'].T
 t=np.arange(len(X))*.5;x=b['x']
 u=savgol_filter(x,41,3,deriv=1,delta=.5)
 p0=np.unwrap(np.angle(X))
 lag=cumulative_trapezoid(u**2/2,t,initial=0)*np.gradient(p0,t)
 err=lag+(Y/X).imag
 moving=err+((x*U+.5*x*x*V)/X).imag
 width=11.39 if float(w)<.4 else 17.52
 return dict(code=p,w=w,L=L,T=T,lag=lag[-1],obs=lag[-1]-err[-1],end=err[-1]/lag[-1],mean=np.mean(err[-121:]/lag[-121:]),worst=max(abs(moving))/lag[-1],offset=max(abs(x[-121:]))/width,sep=max(abs(x))/width,peak=max(abs(u)),energy=b['E'][0])
rows=[score(f) for f in sorted(glob.glob('g_*.npz'))]
if rows:
 wr=csv.DictWriter(open('grid.csv','w'),fieldnames=rows[0].keys());wr.writeheader();wr.writerows(rows)
 def paired(rows):
    for code in set(r['code'] for r in rows):
        pair=[r for r in rows if r['code']==code]
        if len(pair)!=2:continue
        if min(r['lag'] for r in pair)<.02 or max(r['offset'] for r in pair)>.003:continue
        metric=max(max(abs(r['end']),abs(r['mean'])) for r in pair)+.35*max(r['worst'] for r in pair)
        yield metric,code,pair
 for m,k,pair in sorted(paired(rows))[:20]:print(k,round(m,6),*[round(r[key],6) for r in pair for key in ('lag','end','mean','worst','offset')])
