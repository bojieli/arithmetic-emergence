"""Project resonances onto an open set by a certified derivative in cos(q)."""
from interval import I,D
import model,certificate as c
from pathlib import Path
import math,json
def drive(ideal):
    f=I('.2')*I('84.79318771573914').ln()-I('.8')
    g=-f/(1+I('.04')*f) if ideal else I('.2')*I('35.209983648649875').ln()-I('.8')
    return f,g,g,f
def tr(l,dl,ideal):
    a,b,p,q=I(1),I(0),I(0),I(1)
    A,B,P,Q=I(0),I(0),I(0),I(0)
    for f in drive(ideal):
        z=2+I('.04')*(f-l);dz=-I('.04')*dl
        A,B,P,Q=dz*a+z*A-P,dz*b+z*B-Q,A,B
        a,b,p,q=z*a-p,z*b-q,a,b
    return (a+q)/2,(A+Q)/2
def phase(x,n,ideal):
    K=c.K0/n**2 if n>0 else I(D(0),(c.K0/n**2).h)
    H=1+c.K0-K
    l=2*c.dim*(K*(1-x)+H*(1-c.cheb(x,5)))
    dl=-2*c.dim*(K+H*(80*x**4-60*x**2+5))
    return tr(l,dl,ideal)
def bound(row):
    x=I(*map(D,row['x']));n=row['n'];ideal=row['ideal']
    a,da=phase(x,n,ideal);b,db=phase(2*x*x-1,n,ideal)
    df=4*x*db-4*a*da
    assert abs(df).l>0
    return c.encode(df)
if __name__=='__main__':
    printed=tr(I(0),I(0),False)[0]-1
    assert abs(printed).l>0
    rows=[]
    for d in (2,3):
        c.dim=model.dim=d
        for ideal in (True,False):
            for n in [*range(1,257),-256]:
                if d==2 and n==1:guess='-0.5746066454134164'
                else:guess=str(math.cos(model.resonance(n if n>0 else 1e20,1)))
                width='1e-13' if n>0 else ('2e-6' if d==2 else '6e-7')
                v=c.check(n,ideal,guess,width)
                v['derivative']=bound(v)
                rows.append(v)
    minimum=min(abs(I(*map(D,r['derivative']))).l for r in rows)
    result=dict(count=len(rows),printed_intercept=c.encode(printed),min_abs_derivative=str(minimum),
                examples=[r for r in rows if r['n'] in (1,4,-256)])
    print(result['count'],result['printed_intercept'],result['min_abs_derivative'])
    Path('extension.json').write_text(json.dumps(result,indent=2)+'\n')
