from prepare import *
from collections import defaultdict
from statistics import mean
@lru_cache(None)
def linear(low,on):
    r=Rule(N,q,low,on)
    labels={q:-1}
    for k in low:
        labels[k]=-1;labels[k+q]=1
    labels.update({-k:-s for k,s in labels.items()})
    pairs=[]
    for i,a in enumerate(labels):
        for b in list(labels)[i:]:
            z=r.band(a+b)
            if z<=0 or z not in labels:continue
            ta,_,U=r.eig(labels[a]*abs(a));tb,_,V=r.eig(labels[b]*abs(b))
            tz,p,_=r.eig(labels[z]*z)
            x=y=0j
            K=r.kernel(a,b)/(2 if a==b else 1)
            for j,f in enumerate(m.f(on)):
                x,y=(2+.04*(f-r.sym(z)[0]))*x-y+.04*K*U[j]*V[j],x
            c=(y-p.conjugate()*x)/(p-p.conjugate())
            v=c*cmath.exp(1j*tz)
            w=(x-c)*cmath.exp(-1j*tz)
            pairs.append((a,b,z,v,w,ta+tb-tz,ta+tb+tz))
    assert len(pairs)==15
    return r,pairs
def predict(d,rows,period=P):
    row=rows[0]
    r,pairs=linear(tuple(d['low']),d['on'])
    x={k:complex(a,b) for k,a,b,_,_ in row}
    x.update({-k:c.conjugate() for k,c in x.items()})
    Q=Eref*d['scale']**2
    y=defaultdict(complex);c=0j
    for a,b,z,v,w,dp,dm in pairs:
        term=d['gamma']*x[a]*x[b]
        y[z]+=term*v*geom(dp,period)
        if z==q:c+=term*w*geom(dm,period)
    work={i:2*(x[i].conjugate()*v).real*r.coeff(i)/Q for i,v in y.items()}
    L=sum(work[k] for k in r.low);U=sum(work[k+q] for k in r.low)
    return dict(q=work[q],lower=L,upper=U,high=L+U,free=L+U+work[q],empty=r.coeff(q)*(abs(y[q])**2+abs(c)**2)/Q,zm=[y[q].real,y[q].imag],zp=[c.real,c.imag])
if __name__=='__main__':
    out=[]
    for i,d in enumerate(json.load(open('plan.json'))):
        for group in range(4):
            row=predict(d,d['rows'][3*group:3*group+3])
            out.append(dict(case=d['case'],name=d['name'],batch=d['batch'],group=group,**row))
    for i,(name,low,on,*_) in enumerate(cases):
        v=next(r for r in out if r['case']==i)
        random=[r for r in out if r['case']==i and r['group']!=0]
        print(name, *[f'{v[k]:.6g}' for k in ['q','lower','upper','high','free','empty']],f"gain={v['high']/v['q']:.5g}" if v['q'] else '', 'mean ratio', v['empty']/mean(x['empty'] for x in random) if v['q'] else '')
    json.dump(out,open('forecast.json','w'),indent=1)
