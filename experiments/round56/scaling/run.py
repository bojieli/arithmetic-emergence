"""Reconstruct diagnostics for the fixed-frequency amplitude and shape controls."""
from pathlib import Path
from collections import defaultdict
import json,statistics,math
here=Path(__file__).resolve().parent
def gap(x,y):
    return abs(x-y)/max(abs(x),abs(y),1.e-12)
def parse():
    records=[]
    for line in open(here/'data.txt'):
        tag,*v=line.split();v=list(map(float,v))
        if tag=='START':
            width,target,L=v
            data=dict(width=width,target=target,L=L,energy={},calibration=[],rows=[],releases=defaultdict(list))
            records.append(data)
        elif tag=='CAL':data['calibration'].append(v)
        elif tag=='ENERGY':data['energy'][v[0]]=v[1]
        elif tag=='OBS':
            t,r,k,c0,a,c1,g,sq,geom,rms,flux=v
            data['rows'].append(dict(t=t,r=r,k=k,measured=a,small=c0,big=c1,shift_error=max(abs(a-c0),abs(a-c1)),
                gf=g,log_error=abs(a-g),rms_estimate=sq,rms_error=gap(a,sq),envelope_estimate=-.1/r,
                envelope_error=gap(a,-.1/r),geo_amp=geom,rms_amp=rms,flux=flux))
        else:
            a,b,t,r,k,*x=v
            assert tag=='28' and b==0. and len(x)==23
            data['drive']=a
            data['releases'][120 if t<200 else 200,r,k].append((x[17]-x[1])/(2*x[6]))
    for data in records:
        for row in data['rows']:
            h=data['releases'][row['t'],row['r'],row['k']]
            assert len(h)==20
            row['proxy']=statistics.mean(h);row['proxy_sd']=statistics.stdev(h)
        del data['releases']
        ordered=sorted(data['calibration'])
        data['nonmonotone']=any(x[1]>y[1] for x,y in zip(ordered,ordered[1:]))
    return records
def index(data):
    return {(x['L'],x['width'],x['target'],y['t'],y['r'],y['k']):y for x in data for y in x['rows']}
def finite(data,idx):
    energies={d['drive']:d['target'] for d in data if d['width']==.8 and d['L']==200}
    observations={}
    for line in open(here/'finite.txt'):
        a,j,r,e,x=map(float,line.split())
        observations[energies[a],int(j),int(r),round(math.log10(e))]=x
    errors=[]
    rows=[]
    assert len(observations)==512
    for (E,j,r,p),x in observations.items():
        base=idx[200,.8,E,200,r,0]['measured']
        matched=observations.get((E,0,r,p+3*j))
        if j in (1,2) and matched is not None:errors.append(abs(x-matched))
        rows.append(dict(energy=E,scale=[1.,.001,.000001,0.][j],r=r,epsilon=10.**p,force=x,tangent=base if j!=3 else None))
    check=dict(scaling_max=max(errors),vacuum_max=max(abs(x['force']) for x in rows if not x['scale']),
               weak_max=max(gap(x['force'],x['tangent']) for x in rows if x['scale']==1 and x['epsilon']==1e-9))
    print(check)
    return dict(check=check,rows=rows)
def report(idx):
    out={}
    for field in ('measured','proxy','flux'):
        ratios=[idx[L,w,.1,t,r,k][field]/idx[L,w,e,t,r,k][field] for L,w,e,t,r,k in idx if L==200 and e==.0001 and t==200]
        shape=[]
        for L,w,e,t,r,k in idx:
            if L==200 and w==.8 and t==200:
                series=[idx[L,W,e,t,r,k][field] for W in (.45,.8,1.2)]
                shape.append(gap(min(series),max(series)))
        out[field]=dict(minimum=min(ratios),maximum=max(ratios),median=statistics.median(ratios),
                         shape_max=max(shape),shape_median=statistics.median(shape))
    out['matches_20_percent']=sum(abs(r*v['measured']+.1)<=.02 for (L,w,e,t,r,k),v in idx.items() if L==200 and t==200)
    return out
if __name__=='__main__':
    data=parse()
    idx=index(data)
    for d in data:
        print(d['width'],d['target'],d['L'], d['nonmonotone'],'%.5g'%(d['energy'][80]/d['target']-1),
        '%.4g'%d['energy'][240],*(('%.4g %.4g %.4g'%(v['measured']*v['r'],v['proxy']*v['r'],v['rms_error'])) for v in d['rows'] if v['k']==0 and v['t']==200))
    print('max errors',*(max(v[k] for v in idx.values()) for k in ('shift_error','log_error','rms_error')))
    print('size',max(abs(y['measured']-idx[200,*x[1:]]['measured']) for x,y in idx.items() if x[0]==280))
    assert len(idx)==14*24
    assert max(v['log_error'] for v in idx.values())<1e-13
    assert max(v['shift_error'] for v in idx.values())<1e-13
    assert max(abs(d['energy'][80]/d['target']-1) for d in data)<1e-5
    finite_tests=finite(data,idx)
    assert finite_tests['check']['scaling_max']<1e-12
    (here/'results.json').write_text(json.dumps(dict(core=data,finite=finite_tests,summary=report(idx)),indent=2)+'\n')
