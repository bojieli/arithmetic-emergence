"""Inputs are only stationary records and the prescribed wave numbers."""
from pathlib import Path
import math,cmath,json,itertools
from math import pi
D=2*pi/120
dt=.025
r=1+.04*(.2*math.log(84.79318771573914)-.8)
H=((1+1/r)/2)**2
c2=H*(1+.20890894205034952)*(1+r*r)/2
mass=math.sqrt(H*(1+r*r)*.5*.20890894205034952*(5-math.sqrt(5))/2)
count=8
def unwrap(v):
    return [0]+list(itertools.accumulate(math.remainder(x-y,2*pi) for x,y in zip(v,v[1:])))
def cumulants(z,v):
    # Ordinary coefficients of log(sum_j v_j exp(p_j u) / sum_j v_j).
    b=[0j]*(count+1);a=b.copy()
    norm=sum(v)
    for j in range(1,count+1):
        a[j]=sum(t*p**j for p,t in zip(z,v))/(math.factorial(j)*norm)
        b[j]=a[j]-sum(i*b[i]*a[j-i]for i in range(1,j))/j
    return b
def mul(a,b):
    return [sum(a[j]*b[i-j]for j in range(i+1))for i in range(count+1)]
def jets(p,u,J,s):
    A=cumulants(p,u)
    B=cumulants([x-.5*D for x in p],J)
    C=[0.]+[B[n].imag/(s**(2*n)*D) if n%2 else 0. for n in range(1,count+1)]
    z=[1j*t for t in C];z[1]+=.5/s**2
    power=[1.]+[0.]*count;out=[0.]*(count+1)
    for j in range(1,count+1):
        power=mul(power,z)
        if j%2==0:
            for n in range(2,count+1,2):out[n]+=(A[j]*power[n]).imag
    return C,out
def forecast(name,s,mu,ks):
    data=[[]for n in range(321)]
    for z in Path(name+'0.dat').read_text().splitlines():
        t,p,x,y,w,h=map(float,z.split());data[int(t)].append((p,complex(x,y),complex(w,h)))
    raw=[];records=[]
    for t,row in enumerate(data):
        p,u,J=zip(*row)
        raw.append(cmath.phase(sum(u)))
        if t<=300:records.append((p,u,J,*jets(p,u,J,s)))
    rest=unwrap(raw)
    out={}
    for wave in ks:
        keys=['exact','continuous','2','4','6','8']
        xpos={k:[] for k in keys};phi={k:[]for k in keys}
        ell=30*c2*wave*(1/math.sqrt(mass**2+c2*wave**2)-1/math.sqrt(mu**2+c2*wave**2))
        weights=[math.exp(wave*p/(2*s*s)) for p in records[0][0]]
        for t,(p,u,J,C,F) in enumerate(records):
            H=sum(x*w*w for x,w in zip(J,weights))
            x=cmath.phase(H)/D-ell
            j=math.floor(x/dt);f=x/dt-j
            a=sum(y*w*cmath.exp(1j*q*(j*dt+ell))*((1-f)+f*cmath.exp(1j*q*dt))for q,y,w in zip(p,u,weights))
            b=sum(y*w*cmath.exp(1j*q*(x+ell))for q,y,w in zip(p,u,weights))
            for k,z in [('exact',a),('continuous',b)]:
                xpos[k].append(x);phi[k].append(cmath.phase(z))
            for n in (2,4,6,8):
                xpos[str(n)].append(sum(C[i]*wave**i for i in range(1,n,2))-ell)
                phi[str(n)].append(rest[t]-sum((F[i]-records[0][-1][i])*wave**i for i in range(2,n+1,2)))
        for k in ('exact','continuous'):phi[k]=unwrap(phi[k])
        out[str(wave)]=dict(x=xpos,phi=phi)
    return dict(rest=rest,series=[dict(t=i/10,position=C,angle=F) for i,(_,_,_,C,F)in enumerate(records)],data=out)
if __name__=='__main__':
    for name,s,mu in [('focal',.2,.9),('broad',.4,.75)]:
        z=forecast(name,s,mu,[.075,.1,.125,.15,.175,.2,.225,.275,-.175]+([.05]if name=='broad'else []))
        Path(name+'.json').write_text(json.dumps(z))
