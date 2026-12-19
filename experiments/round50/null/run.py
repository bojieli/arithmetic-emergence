"""Projected restoring-force bounds for three simultaneous probes."""
import math,cmath,collections,json,statistics
from pathlib import Path
here=Path(__file__).resolve().parent
K=[4*math.sin(k/2)**2 for k in (math.pi/10,2*math.pi/5,4*math.pi/5)]
J=range(3)
def reference(length):
    r=[];b=a=.5
    for t in range(length):
        s=math.log(b*b)
        r.append(.8-.1*s)
        a,b=b,2*b-a+.04*(-b+.1*b*s)
    return r
R=reference(49)
def read(name="raw.txt"):
    d=collections.defaultdict(list)
    for row in open(here/name):
        m,seed,g,b,amp,t,s,*v=map(float,row.split())
        vals=d[int(m),int(g),int(b),amp,int(seed)]
        assert len(vals)==t
        vals.append([s]+[val for x,y,p,a,c in zip(*[iter(v)]*5) for val in (complex(x,y),complex(a,c),p)])
    return d
def avg(rows):
    return [[sum(x)/len(rows) for x in zip(*samples)] for samples in zip(*rows)]
def stats(rows,T):
    full=sig=fit=add=hold=held=aff=high=free=err=0.;coh=1.
    prev=[cmath.exp(-2j*math.asin(.1*math.sqrt(R[0]+k))) for k in K]
    for t,row in enumerate(rows[:T]):
        ds=row[0];q=row[1::3];D=row[2::3];P=row[3::3]
        base=[q[j]*(R[t]+K[j]) for j in J]
        den=sum(abs(x)**2 for x in base)
        scale=sum(x.conjugate()*y for x,y in zip(base,D))/den
        low=D[0]/base[0]
        full+=den
        d0,d1=[D[j]/q[j] for j in (0,1)]
        predicted=(d0+(d1-d0)*(K[2]-K[0])/(K[1]-K[0]))*q[2]
        aff+=abs(D[2]-predicted)**2;high+=abs(D[2])**2
        for j in J:
            actual=-(rows[t+1][1+3*j]-2*q[j]+prev[j])/.04-base[j]
            err=max(err,abs(actual-D[j]))
            coh=min(coh,abs(q[j])**2/P[j])
            sig+=abs(D[j])**2
            fit+=abs(D[j]-scale*base[j])**2
            add+=abs(D[j]-ds*q[j])**2
            if j:
                hold+=abs(D[j]-low*base[j])**2;held+=abs(D[j])**2
        prev=q
    return dict(signal=math.sqrt(sig/full),minimum_common_residual=math.sqrt(fit/sig),
        additive_error=math.sqrt(add/sig),low_only_error=math.sqrt(hold/held),
        affine_high_error=math.sqrt(aff/high),min_coherence=coh,residual_check=err)
def cpu(d):
    qerr=derr=0.
    for line in open(here/'control.txt'):
        b,t,k,x,y,s,a=map(float,line.split())
        row=d[40,0,int(b),.15,1][int(t)]
        qerr=max(qerr,abs(row[int(3*k+1)]-complex(x,y)))
        derr=max(derr,abs(row[int(3*k+2)]-complex(s,a)))
    return dict(projection_error=qerr,force_error=derr)
def energy(a,b):
    V=lambda x:.05*x*x*(1-math.log(x*x))
    diff=lambda x:.5*(25*x*x+.5*x+V(.5+x)-V(.5))
    return .05*(diff(a)+diff(-a)) if b else .1*diff(a)
def first():
    # Linearized mean variation for any one-sign mask occupying ten percent.
    r0=R[0];b=z=.5;f=.1;g=0.
    p=[cmath.exp(-2j*math.asin(.1*math.sqrt(r0+k))) for k in K]
    q=[1.]*3;rows=[]
    for r in R:
        s=-.2*f/b
        rows.append([s]+[x for v in q for x in (v,s*v,abs(v)**2)])
        p,q=q,[(2-.04*(r+k))*v-u for k,u,v in zip(K,p,q)]
        f,g=(2-.04*r)*f-g,f
        z,b=b,2*b-z+.04*(-b+.1*b*math.log(b*b))
    return rows

def weak(d):
    second=read('second.txt');out=[]
    assert len(second)==24
    for balanced in (0,1):
        for m in (40,80,160,240):
            for g in (0,1):
                curves=[second[m,g,1,1.,i] if balanced else first() for i in (1,2,3)]
                finite=avg([d[m,g,balanced,.00015,i] for i in (1,2,3)])
                limiting=avg(curves)
                for T in (12,24,48):
                    limit=stats(limiting,T)
                    del limit['residual_check']
                    a=.00015**(1+balanced)
                    relative=math.sqrt(sum(abs(x[j]-a*y[j])**2 for x,y in zip(finite[:T],limiting[:T]) for j in (2,5,8))
                                        /sum(abs(x[j])**2 for x in finite[:T] for j in (2,5,8)))
                    out.append(dict(side=m,blocks=g,balanced=balanced,t=T,limit=limit,finite_relative_gap=relative))
                    if m==240 and T==48:print('limit',g,balanced,limit,relative)
    return out

if __name__=='__main__':
    d=read()
    checks=cpu(d)
    checks['null_force']=max(abs(x) for key,rows in d.items() if key[3]==0 for row in rows for x in row[2::3])
    c=[R[0]+k for k in K]
    checks['initial_common_bound']=math.sqrt(1-sum(c)**2/(3*sum(x*x for x in c)))
    results=[]
    for m,g,b,a in sorted(set(key[:4] for key in d if key[3])):
        rows=[d[m,g,b,a,i] for i in (1,2,3)]
        for t in (12,24,48):
            individual=[stats(r,t) for r in rows]
            mean=stats(avg(rows),t)
            results.append(dict(side=m,blocks=g,balanced=b,amplitude=a,t=t,excess_energy_per_site=energy(a,b),coherent=mean,individual=individual))
            if t==48 and m==240:print(m,g,b,a,*('%.5g'%x for x in mean.values()))
    checks['max_identity_error']=max(z['residual_check'] for row in results for z in row['individual'])
    assert len(d)==196 and len(results)==192
    assert checks['null_force']<1e-12 and checks['projection_error']<1e-9 and checks['force_error']<1e-10
    assert checks['max_identity_error']<1e-10
    assert min(x['minimum_common_residual'] for row in results for x in row['individual'])>.41
    tests=weak(d)
    assert max(x['finite_relative_gap'] for x in tests)<.004
    print(checks)
    (here/'results.json').write_text(json.dumps(dict(checks=checks,tests=results,weak=tests),indent=2)+'\n')
