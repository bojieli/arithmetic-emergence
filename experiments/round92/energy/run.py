from math import exp,log,fsum,sqrt
from statistics import fmean
from pathlib import Path
import json
h=.2
C=12*(1+.20890894205034952)
A=84.79318771573914
B=A*(1-h*h*(C+1-.2*log(A)))
seq=[A,B,-B,-A,-A,-B,B,A]

def initial(c):
    def norm(i,j,w):
        d=h*(j if j<=i/2 else j-i)
        return exp(-d*d/w**2)
    m,n,s=c['m'],c['n'],c['width']
    x=fsum(norm(m,j,s)*c['cell'][j%5]**2 for j in range(m))
    y=fsum(norm(m,j,s) for j in range(m))
    z=fsum(norm(n,j,s) for j in range(n))
    return 2.5*c['amp']**2*h**3*x*y*z

def forecast(c):
    L=c['eigen']
    s=initial(c)
    v=1.;past=complex(*c['previous'])
    m=0.;old=0.
    pred=[]
    for t in range(c['steps']+1):
        U=seq[t%8]
        fp=-.8+.2*log(abs(U))
        nextv=(2+h*h*(fp-L))*v-past
        nextm=(2+h*h*(fp-C))*m-old+h*h*.1/U*abs(v)**2
        if t%8==0:
            u_dot=(seq[(t+1)%8]-seq[(t-1)%8])/(2*h)
            v_dot=(nextv-past)/(2*h)
            m_dot=(nextm-old)/(2*h)
            quadratic=.5*s*(abs(v_dot)**2+(L-fp)*abs(v)**2)
            interaction=s*(u_dot*m_dot+(C+1-.2*log(abs(U)))*U*m)
            pred.append([quadratic,quadratic+interaction])
        v,past=nextv,v
        m,old=nextm,m
    return pred
def crossing(data):
    for i in range(1,len(data)):
        x=data[i-1][1];y=data[i][1]
        if y*x<0:return (i-1+x/(x-y))*8*h
    return None
def rms(x):return sqrt(fmean(t*t for t in x))
out=[]
for z in json.loads(Path('observations.json').read_text()):
    c=z['c'];obs=z['observed'];pred=forecast(c)
    assert len(obs)==len(pred)
    scale=pred[0][1]
    diff=[[(x-y)/scale for x,y in zip(a,b)] for a,b in zip(obs,pred)]
    y=dict(n=z['n'],i=z['i'],amp=c['amp'],scale=scale,initial=obs[0][1]/scale,quadratic_error=rms(a for a,b in diff),interaction_error=rms(b-a for a,b in diff),signed_error=rms(b for a,b in diff),
      zero_pred=crossing(pred),zero_measured=crossing(obs),predicted_min=min(p[1] for p in pred)/scale,observed_min=min(p[1] for p in obs)/scale)
    if c['amp']==.2:
        print(y)
        y['predicted']=pred
    out.append(y)
Path('results.json').write_text(json.dumps(out,indent=1)+'\n')
