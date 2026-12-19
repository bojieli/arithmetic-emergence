from decimal import Decimal as D, getcontext
import json,math
from pathlib import Path
getcontext().prec=65
pi=D('3.14159265358979323846264338327950288419716939937510582097494459230')
def cos(x):
    x=x%(2*pi);x=x if x<=pi else x-2*pi
    t=r=D(1)
    for j in range(1,51):
        t*=-x*x/(2*j*(2*j-1))
        r+=t
    return r
def eigen(r,index):
    n=r['n'];N=r['N'];k=r['modes'][index][0]
    theta=r['theta'][index]
    x=2*pi*k/N
    f0=.2*math.log(84.79318771573914)-.8
    f1=-f0/(1+.04*f0)
    K=.20890894205034952/n**2
    H=1+.20890894205034952-K
    L=6*(D(K)*(1-cos(x))+D(H)*(1-cos(5*x)))
    a,b,c,d=D(1),D(0),D(0),D(1)
    for f in [f0,f1,f1,f0]:
        v=2+D(.04)*(D(f)-L)
        a,b,c,d=v*a-c,v*b-d,a,b
    t=D(theta)
    for _ in range(5):
        t+=(cos(t)-(a+d)/2)/cos(pi/2-t)
    return t
def predict():
    out=[]
    for device in (6,7):
        r=json.loads(Path(f'schedule{device}.json').read_text())[0]
        z=[]
        for k,w in enumerate(r['theta']):
            t=eigen(r,k)
            z.append([float(t*p-D(w*p)) for p in r['periods']])
        z.append([2*x+y+h for x,y,h in zip(*z)])
        print(r['n'],[v[-1] for v in z])
        out.append(dict(n=r['n'],offset=z))
    Path('precision.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':predict()
