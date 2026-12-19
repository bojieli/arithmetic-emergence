import numpy as np,csv
from pathlib import Path

def radial(tag):
 d=np.fromfile('../../round483/after/'+tag+'.bin').reshape(-1,103)
 return (d[:,3:53:2]+1j*d[:,4:53:2]).reshape(-1,5,5)

def phases(u):
 # Geometric curvature for each fan triangle, adding to the closed projective polygon.
 z=(u[1:]*u[:-1].conj()).sum(1)
 q=u@u[0].conj()
 geom=np.r_[0,np.cumsum(np.angle(q[:-1]*z*q[1:].conj()))]
 phi=np.unwrap(np.angle(q))
 adaptive=np.r_[0,np.cumsum(np.angle(z))]
 return phi,adaptive,geom,abs(q)

def score(tag,W,c=None,rad=False):
 w=W.reshape(len(W),-1)
 norm=np.linalg.norm(w,axis=1)
 u=w/norm[:,None]
 t=np.arange(len(w))*2
 phi,ad,geo,overlap=phases(u)
 # independent gauge and temporal convergence tests
 gauge=np.exp(1j*np.random.default_rng(489).uniform(-np.pi,np.pi,len(u)))
 invariant=phases(u*gauge[:,None])[2]
 assert max(abs(invariant-geo))<1e-8
 assert max(abs(phi+geo-ad))<1e-7
 sub=max(abs(phases(u[::2])[2]-geo[::2]))
 low,high=(3000,9000) if rad else (0,1000)
 if t[-1]<=high:return
 pre=(t>=low)&(t<high)
 def residual(y):return y-np.polyval(np.polyfit(t[pre],y[pre],1),t)
 raw=residual(phi)
 total=residual(ad)
 geoerr=residual(geo)
 intensity=(abs(W)**2).sum(axis=1)
 f=np.stack([(norm/norm[0])**2,1-overlap**2,(intensity**2).mean(axis=1)/intensity.mean(axis=1)**2],axis=1)
 f-=f[pre].mean(axis=0)
 F=np.vstack([np.zeros(3),np.cumsum(f[:-1]+f[1:],axis=0)])
 F-=F[pre].mean(axis=0)
 if c is None:
    fit=(t>=high)&(t<25000)
    c=np.linalg.lstsq(F[fit],raw[fit],rcond=None)[0]
    print('coefficients',c,'condition',np.linalg.cond(F[fit]))
 adjusted=phi-F@c
 corrected=raw-F@c
 threshold=25000 if rad else high
 test=t>=threshold
 late=(t>=20000)&(t<25000)
 def post(x):
    return max(abs((x-np.polyval(np.polyfit(t[late],x[late],1),t))[test])) if rad else np.nan
 def other(z):
    return total[-1]-residual(np.unwrap(np.angle(z)))[-1]
 row=[tag,t[-1],min(norm/norm[0]),min(overlap),min(norm*overlap/norm[0]),max(abs(np.diff(adjusted))),total[-1],raw[-1],geoerr[-1],geoerr[-1]/total[-1],other(W[:,0,0]),other(W[:,0,:].sum(1)),sub,max(abs(total[test])),max(abs(raw[test])),max(abs(corrected[test])),post(phi),post(adjusted),max(abs(corrected[t>=high]))]
 out.writerow(row)
 print(tag,*['%.6g'%x for x in row[1:]])
 return c
if __name__=='__main__':
 with open('transfer.csv','w') as fp:
    out=csv.writer(fp)
    out.writerow('tag T norm overlap projection step adEnd rawEnd geoEnd fraction geo_y0 geo_mean sub adMax rawMax correctedMax refitRaw refitCorrected correctedFull'.split())
    c=score('base',radial('base'),None,True)
    for k in ['half','dt','zero']:score(k,radial(k),c,True)
    for p in sorted(Path('frozen').glob('*.npz')):score(p.stem,np.load(p)['W'],c)
