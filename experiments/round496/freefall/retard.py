from extra import extras
from score import *
from long import plan
def rates(job,width):
 p,D,j,kind,h,dt,T=job
 t=np.arange(T+1)
 both=[observe(job,side,width) for side in [-1,1]]
 for side in [0,1]:
    X,V,phi,amp,grad=both[side]
    Y,U=both[1-side][:2]
    rest=reference(p[side],h,dt,T)
    sign=1-2*side
    d=abs(X-Y)
    r=d.copy()
    for _ in range(12):
        r=abs(X-np.interp(t-r,t,Y))
    source=-sign*np.interp(t-r,t,U)
    A=profiles[p[1-side]][1]
    S=A/d
    R=A/r*np.sqrt((1+source)/(1-source))
    for lo,hi in ([(300,450),(450,600)] if T==600 else [(450,600),(700,900),(900,1100),(700,1100)]):
        g=(t>=lo)&(t<=hi)
        slope=lambda y:np.polyfit(t[g],y[g],1)[0]
        integ=lambda y:slope(cumulative_trapezoid(y,t,initial=0))
        w=slope(rest)
        obs=slope(phi-rest)/w
        grav=integ(-S);gravret=integ(-R)
        kin=integ((1-R)*(np.sqrt(1-V*V)-1))
        pred=-(1-R)*V/np.sqrt(1-V*V)
        response=np.dot(grad[g],pred[g])/w/np.dot(pred[g],pred[g])
        yield [*job,width,side,lo,hi,amp,X[-1]-X[0],max(abs(V)),min(d[g]),obs,grav,gravret,kin,obs-grav-kin,obs-gravret-kin,(obs-gravret)/kin,response]
if __name__=='__main__':
 with open('retarded.csv','w') as fp:
    out=csv.writer(fp)
    out.writerow('p D j kind h dt T width side start end amp disp vmax mind measured scalar retarded kinetic error corrected ratio gradient'.split())
    for lane in (2,1):
        for job in [*jobs(lane),*plan(lane),*extras(lane)]:
            if job[3] not in ['pair','unscaled'] or job[-1]==320 or not Path(name(job)).exists():continue
            for width in [30,40,50]:
                out.writerows(rates(job,width))
