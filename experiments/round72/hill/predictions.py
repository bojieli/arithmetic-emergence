"""Finite-time forecasts fixed before new pilot data."""
from hill import integrate,matrix,matvec,lam
from gpu import weights
import math,json,functools
from pathlib import Path
def grids(v,t,n,T):
    duration=t*math.sqrt(1-v*v/1.01)
    periods=int(duration/(2*T))
    tail=duration-periods*2*T
    lower,upper=0.,1.
    for _ in range(44):
        m=(lower+upper)/2
        if integrate(m,256)[2]<min(tail,2*T-tail):lower=m
        else:upper=m
    return periods,tail>T,integrate((lower+upper)/2,n)
def predictions(n):
    q=integrate(1,n);T=q[2]
    F=math.sqrt(1.3+.25*lam)
    out=[]
    for v in (.35,0.):
        for t in (30,60,90,120):
            periods,beyond,rest=grids(v,t,n,T)
            for i,k in enumerate(weights):
                delta=k*lam;a,b,c,d=matrix(q,delta)
                trace=2*(a*d+b*c)
                rate=math.acosh(max(1,abs(trace)/2))/(2*T)
                z=1,1j*F
                for _ in range(periods):z=matvec((a*d+b*c,2*b*d,2*a*c,a*d+b*c),z)
                if not beyond:z=matvec(matrix(rest,delta),z)
                else:
                    x,p=matvec((a,b,c,d),z)
                    x,p=matvec((d,-b,-c,a),(x,-p))
                    x,p=matvec(matrix(rest,delta),(x,p))
                    z=x,-p
                gain=(abs(z[0])**2+abs(z[1])**2)/(1+F*F)
                out.append(dict(v=v,t=t,i=i,k=k,gain=gain,trace=trace,rate=rate))
    return out
if __name__=='__main__':
    A=predictions(1024);B=predictions(4096)
    assert max(abs(a['gain']/b['gain']-1) for a,b in zip(A,B))<.0001
    Path('predicted.json').write_text(json.dumps(B,indent=1)+'\n')
    for z in B:
        if z['v']==.35 and z['t'] in (60,120):print(z['k'],z['t'],round(z['gain'],4))
