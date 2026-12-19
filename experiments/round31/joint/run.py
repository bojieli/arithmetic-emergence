import json,math,statistics,random,tempfile,subprocess
from pathlib import Path
def predict(m,k,peak,f,q,mode):
    a=.1
    C=1.3+(2*m*m*math.sin(math.pi*k/(12*m*m)))**2
    if mode=='amplitude':
        W2=C-a*math.log(peak**2)
        g=math.sqrt(1+q*q/W2);w=math.sqrt(W2)
        return (q/(w*g),w/g,peak**2*g*(W2+a/2),peak**2*w)
    if abs(q)>=f:return None
    W2=f*f-q*q
    if mode=='grid':W2=f*f-(2*m*math.sin(q/(2*m)))**2
    g=f/math.sqrt(W2)
    intensity=math.exp((C-W2)/a)
    return (q/f,math.sqrt(W2)/g,intensity*g*(W2+a/2),intensity*math.sqrt(W2))
def estimate(items,m,mode,sd,short=False):
    rng=random.Random(845)
    errs=[];bad=0
    for n,k,v,A,d,peak,f,q,V,R,E,Q,narrow,kick,drift in items:
        if m!=n or d!=12:continue
        for _ in range(40 if sd else 1):
            # Independent errors per detector phase. The two differences span .5 and 1.
            z=predict(m,k,peak*math.exp(rng.gauss(0,sd)),f+rng.gauss(0,2*math.sqrt(2)*sd),(narrow+2*rng.gauss(0,math.sqrt(2)*sd) if short else q+rng.gauss(0,math.sqrt(2)*sd)),mode)
            if z is None:bad+=1;continue
            errs.append([abs(z[0]-V),abs(z[1]/R-1),abs(z[2]/E-1),abs(z[3]/Q-1)])
    def stat(x):return [statistics.median(x),sorted(x)[math.ceil(len(x)*.95)-1],max(x)]
    return dict(short=short,n=m,method=mode,sd=sd,invalid=bad,valid=len(errs),metrics=list(map(stat,zip(*errs))))
with tempfile.TemporaryDirectory() as t:
    exe=Path(t)/'wave'
    subprocess.run(['c++','-std=c++17','-O3','wave.cpp','-o',exe],check=True)
    items=[list(map(float,r.split())) for r in subprocess.check_output([exe],text=True).splitlines()]
assert len(items)==315
checks=max(abs(a[j]-b[j]) for a,b in zip(items[135:225:2],items[136:225:2]) for j in range(5,12))
rows=[estimate(items[:225],m,method,sd) for m in (2,4,8,16) for method in ['phase','grid','amplitude'] for sd in [0,.001,.01]]
rows.extend(estimate(items[:225],m,method,sd,True) for m in (4,8,16) for method in ['phase','grid','amplitude'] for sd in [0,.001,.01])
for row in rows:
 if not row['sd'] or row['n']==16:print(row['n'],row['method'],row['sd'],row['invalid'],[round(x[0],7) for x in row['metrics']])
print(checks,max(abs(r[-1]) for r in items))
def diagnose(rows,sd,num):
    rng=random.Random(77083)
    out=[]
    for row in rows:
        m,k,v,A,d,peak,f,q,V,R,E,Q,narrow,kick,drift=row
        if m!=16 or d!=12:continue
        for _ in range(20):
            # Internal samples at equal spacing in the circle, single harmonic by preparation.
            z=[cmath.exp(1j*(math.tau*k*j/num+rng.gauss(0,sd))) for j in range(num)]
            label=max(range(-num//2,num//2),key=lambda t:abs(sum(x*cmath.exp(-1j*math.tau*t*j/num) for j,x in enumerate(z))))
            X=peak*math.exp(rng.gauss(0,sd));F=f+rng.gauss(0,2*math.sqrt(2)*sd);S=q+rng.gauss(0,math.sqrt(2)*sd)
            pred=predict(m,label,X,F,S,'amplitude')
            residual=abs(F-math.sqrt(1.3+(2*m*m*math.sin(math.pi*label/(12*m*m)))**2-.1*math.log(X*X)+S*S))
            out.append((label==k,abs(pred[2]/E-1),residual>.02))
    return dict(samples=num,sd=sd,N=len(out),right=sum(x[0] for x in out),median=statistics.median(x[1] for x in out),flag=sum(x[2] for x in out))
import cmath
controls=[dict(group=g,**diagnose(data,sd,num)) for g,data in [('nominal',items[:225]),('perturbed',items[225:])] for sd in (0,.001,.01) for num in (12,6)]
for x in controls:print(x)
Path('results.json').write_text(json.dumps(dict(observations=items,summary=rows,controls=controls,stepcheck=checks),indent=1)+'\n')
