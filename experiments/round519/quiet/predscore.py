from measure import *
import glob,csv
def predict(file):
 _,k,w,h,dt,L,v,T,m=file[:-4].split('_')
 d=np.load(file);z=d['W'];t=np.arange(len(z))*.5;x=d['x']
 u=savgol_filter(x,41,3,deriv=1,delta=.5)
 ref=np.unwrap(np.angle(z[:,0]))
 actual=-(z[:,1]/z[:,0]).imag
 deficit=cumulative_trapezoid(u**2/2,t,initial=0)*np.gradient(ref,t)
 q=deficit-actual
 return dict(k=k,w=w,h=h,dt=dt,L=L,v=v,T=T,m=m,end=x[-1],speed=u[-1],maxX=max(abs(x)),maxV=max(abs(u)),lag=deficit[-1],obs=actual[-1],err=q[-1]/deficit[-1],avg=np.mean(q[-121:]/deficit[-121:]),amp=(z[-1,1]/z[-1,0]).real,E=d['E'][0])
if __name__=='__main__':
 rows=[predict(f) for f in sorted(glob.glob('p_*.npz'))]
 if rows:
    wr=csv.DictWriter(open('forecast.csv','w'),fieldnames=rows[0].keys());wr.writeheader();wr.writerows(rows);print(*rows[0].keys())
    for r in rows:print(*[f'{x:.5g}' if isinstance(x,float) else x for x in r.values()])
