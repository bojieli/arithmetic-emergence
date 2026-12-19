from cases import cases
from math import fsum,cos,log,pi,tau
from cmath import phase,exp
from pathlib import Path
from array import array
import json,hashlib
A=84.79318771573914
K=.20890894205034952
h=.2
def amplitude(e,b,t):
    U=last=A
    for i in range(t+1):
        U,last=2*U-last+h*h*U*(.1*log(U*U)-1-12*(1+K)),U
    steps={1:K,-1:K,5:1.,-5:1.}
    d=(10,6,2,-2,-6)[b]
    g=sum(r*r*steps[d-i] for i,r in steps.items() if d-i in steps)
    return 20*h*h*(e*h*h)**3*g/(40*U*U)
def coeff(y,L,k):
    # Exact sliding DFT in real arithmetic, reset every L to limit roundoff.
    w=exp(-1j*tau*k/L);n=len(y)
    for s in range(n):
        if not s%L:z=sum(v*w**j for j,v in enumerate(y[s:s+L]))
        yield 2*z/L
        z=(z-y[s]+y[(s+L)%n])/w
def read(i):
    x=array('d',Path(f't{i}.bin').read_bytes())
    P=cases()[i][0]*5
    assert len(x)==36*9*P
    return x
def curve(x,P,a,b,t,d):
    base=((a+1)*6+b+1)*9*P+t*3*P
    return x[base+d:base+3*P:3]
def score(i,x,d,digits=None):
    L,q,e,s,pre=cases()[i]
    P=L*5
    obs=[]
    for a in range(-1,5):
        for b in range(-1,5):
            real=min(a,b)>=0
            expected=q*a*b%5 if real else None
            lead=amplitude(e,b,pre) if real else None
            row=dict(a=a,b=b,k=expected,lead=lead,right=0,plus_right=0,abstain=0,early=0,minmag=1e100,maxmag=0,
                     maxweak=0,maxerr=0 if real else None,magerror=0 if real else None)
            for t in range(3):
                y=curve(x,P,a,b,t,d)
                if digits!=None:y=[round(v,digits) for v in y]
                for j,(z,v) in enumerate(zip(coeff(y,L,1),coeff(y,L,2))):
                    u,w=abs(z),abs(v)
                    valid=min(u,w)>1e-10
                    if t<2:
                        row['early']+=valid
                        continue
                    row['maxweak']=max(row['maxweak'],min(u,w))
                    row['minmag']=min(row['minmag'],u,w)
                    row['maxmag']=max(row['maxmag'],u,w)
                    signal=-z*z*v.conjugate()
                    phi=phase(signal)
                    decode=lambda p:3*round(5*p/tau)%5 if valid else None
                    label=decode(phi)
                    row['right']+=label==expected
                    row['plus_right']+=decode(phase(-signal))==expected
                    row['abstain']+=not valid
                    if not j:row['first']=[label,u,w,phi]
                    if real:
                        row['maxerr']=max(row['maxerr'],abs(phase(exp(1j*(phi-2*tau*expected/5)))))
                        row['magerror']=max(row['magerror'],abs(u/lead-1),abs(w/lead-1))
            obs.append(row)
    active=[r for r in obs if r['k']!=None];blank=[r for r in obs if r['k']==None]
    return dict(index=i,L=L,q=q,e=e,source=s,pre=pre,d=d,digits=digits,origins=P,
       failures=25*P-sum(r['right'] for r in active),abstain=sum(r['abstain'] for r in active),
       allgood=sum(r['right']==P for r in active),pluspass=sum(r['plus_right'] for r in active),
       false=11*P-sum(r['right'] for r in blank),early=sum(r['early'] for r in obs),
       peak=max(r['maxmag'] for r in active),minimum=min(r['minmag'] for r in active),
       blank=max(r['maxweak'] for r in blank),maxerr=max(r['maxerr'] for r in active),
       magerror=max(r['magerror'] for r in active),rows=obs)
if __name__=='__main__':
    for line in Path('protocol.sha256').read_text().splitlines():
        sha,f=line.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    out=[]
    for i,c in enumerate(cases()):
        x=read(i)
        for d in range(3):
            r=score(i,x,d)
            out.append(r)
            if i<12 and (d>0 or c[1]!=1):continue
            print(i,c,d,r['failures'],r['abstain'],r['false'],r['early'],*[f'{r[k]:.3g}' for k in ('minimum','blank','maxerr','magerror')],flush=True)
    Path('results.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
