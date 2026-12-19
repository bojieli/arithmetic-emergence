from ax import *
from scipy.optimize import minimize_scalar
from pathlib import Path
from functools import lru_cache
import csv
t=np.arange(121)*.5
@lru_cache(None)
def field(job):
 a=np.load('axis_'+'_'.join(map(str,job))+'.npz')
 z,W=a['z'],a['W']
 I=(abs(W)**2).sum(axis=2)
 x=[]
 for row in I:
    k=np.argmax(row)
    assert 4<=k<len(z)-4
    s=CubicSpline(z[k-4:k+5],-row[k-4:k+5])
    x.append(minimize_scalar(s,bounds=(z[k-1],z[k+1]),method='bounded').x)
 return z,W,np.array(x),I@z/I.sum(axis=1)
def read(job,start,method):
 w,v,h,dt,style=job
 z,W,x,xc=field(job)
 cond=t>=start
 def rate(y):return np.polyfit(t[cond],y[cond],1)[0]
 slope,offset=np.polyfit(t[cond],(x if method=='peak' else xc)[cond],1)
 track=slope*t+offset
 moving=CubicSpline(z,W[:,:,0],axis=1)(track).diagonal()
 rest=field((w,0,h,dt,'fresh' if style=='fresh' else 'boost'))[1][:,len(z)//2,0]
 phi=np.unwrap(np.angle(moving))
 ph0=np.unwrap(np.angle(rest))
 ratio=rate(phi)/rate(ph0)
 pred=np.sqrt(1-slope*slope)
 calibrated=CubicSpline(t,ph0)(t*pred)
 err=rate(phi-calibrated)/rate(ph0)
 return slope,ratio,pred,ratio-pred,err,min(abs(moving/moving[0])),max(abs(np.diff(phi))),np.std(x-track)
if __name__=='__main__':
 with open('score.csv','w') as f:
    out=csv.writer(f)
    out.writerow('w vnom h dt style start method speed ratio pred error historyerror amp maxstep jitter'.split())
    from low import low
    for job in list(jobs())+list(low()):
        if not Path('axis_'+'_'.join(map(str,job))+'.npz').exists():continue
        for start in (0,15):
            for method in ('peak','centroid'):
                result=read(job,start,method)
                out.writerow([*job,start,method,*result])
                if start==0 and method=='peak':print(*job,*['%.7g'%x for x in result])
