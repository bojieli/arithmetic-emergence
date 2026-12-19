from sep_score import *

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
