import math,cmath,json,hashlib
from math import tau
from cmath import exp,phase
from array import array
from pathlib import Path
from cases import cases
K=.20890894205034952
H=.2
V=35.20998364864988
names=('primary','linear','early','raw','single','no_fourth','no_gain','d13','d12','d11','d10','d9','k8','k6','k4','k2')
def coeff(y,L,k):
    w=exp(-1j*tau*k/L);n=len(y)
    for s in range(n):
        if not s%L:z=sum(v*w**j for j,v in enumerate(y[s:s+L]))
        yield 2*z/L
        z=(z-y[s]+y[(s+L)%n])/w
def amplitude(M,e,b):
    steps={1:K,-1:K,5:1.,-5:1.}
    d=(10,6,2,-2,-6)[b]
    return (M//5)*H**2*(e*H**2)**3*sum(r*r*steps[d-i] for i,r in steps.items() if d-i in steps)/(40*V*V)
def get(i):
    x=array('d',Path(f'o{i}.bin').read_bytes())
    assert len(x)==36*18*5*cases()[i][1]
    assert all(map(math.isfinite,x))
    return x
def curve(x,P,a,b,d):
    start=((a+1)*6+b+1)*P*18
    return x[start+d:start+18*P:18]
def score(i,x,d):
    M,L,q,t,s,sx,sy,sw,e,p,r,mod,sl,shape=cases()[i];P=5*L
    rows=[]
    for a in range(-1,5):
        for b in range(-1,5):
            live=min(a,b)>=0
            expected=q*a*b%5 if live else None
            mag=amplitude(M,e,b) if live else None
            corr=3*p-4*r
            row=dict(a=a,b=b,expected=expected,mag=mag,right=0,absent=0,minimum=1e100,maxweak=0,maxerr=0,residual=0,magerror=0)
            y=curve(x,P,a,b,d)
            for j,(z,v) in enumerate(zip(coeff(y,L,1),coeff(y,L,2))):
                m=min(abs(z),abs(v))
                phi=phase(-z*z*v.conjugate())
                label=3*round(5*phi/tau)%5 if m>1e-10 else None
                row['right']+=label==expected
                row['absent']+=label==None
                row['minimum']=min(row['minimum'],m)
                row['maxweak']=max(row['maxweak'],m)
                if not j:row['first']=[label,abs(z),abs(v),phi]
                if live:
                    err=phi-2*tau*expected/5
                    row['maxerr']=max(row['maxerr'],abs(math.remainder(err,tau)))
                    row['residual']=max(row['residual'],abs(math.remainder(err-corr,tau)))
                    row['magerror']=max(row['magerror'],abs(abs(z)/mag-1),abs(abs(v)/mag-1))
            rows.append(row)
    live=[r for r in rows if r['expected']!=None];blank=[r for r in rows if r['expected']==None]
    out=dict(name=names[d],fail=25*P-sum(r['right'] for r in live),
                blank=11*P-sum(r['right'] for r in blank),silent=sum(r['absent'] for r in live),
                good=sum(r['right']==P for r in live),trigger=36*P-sum(r['absent'] for r in rows),
                maxerr=max(r['maxerr'] for r in live),residual=max(r['residual'] for r in live),magerror=max(r['magerror'] for r in live),
                minimum=min(r['minimum'] for r in live),blankmax=max(r['maxweak'] for r in blank))
    if d==0:out['rows']=rows
    return out
def run():
    for line in Path('protocol.sha256').read_text().splitlines():
        sha,f=line.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    out=[]
    for i,c in enumerate(cases()):
        x=get(i);r=dict(i=i,config=c,lo=min(x[16::18]),hi=max(x[17::18]),origins=5*c[1])
        for d,name in enumerate(names):r[name]=score(i,x,d)
        out.append(r)
        a=r['primary']
        print(i,a['fail'],a['silent'],a['blank'],r['early']['trigger'],r['linear']['fail'],r['linear']['blank'],*[f'{a[k]:.4g}' for k in ('maxerr','residual','magerror','minimum','blankmax')],flush=True)
    return out
if __name__=='__main__':
    Path('results.json').write_text(json.dumps(run(),indent=1,allow_nan=False)+'\n')
