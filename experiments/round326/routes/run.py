from prepare import *
from collections import Counter
import sys
peak=lambda z:max(map(abs,z))
sub=lambda a,b:[x-y for x,y in zip(a,b)]
pack=lambda z:[[x.real,x.imag] for x in z]
orders=[0,2,4];targets=[6,5,4]
def forecast():
    src={}
    for line in Path('forecast.txt').read_text().splitlines():
        v=line.split();assert len(v)==14
        idx,p=map(int,v[:2]);src[idx,p]=[complex(float(x),float(y)) for x,y in zip(v[2::2],v[3::2])]
    return src
def load(design,partial):
    raw={}
    for k in range(4):
        path=Path(f'raw{k}.txt')
        if partial and not path.exists():continue
        for line in path.read_text().splitlines():
            v=line.split();assert len(v)==35
            idx,j,t=map(int,v[:3]);assert 20*k<=idx<20*k+20
            z=[complex(float(x),float(y)) for x,y in zip(v[3::2],v[4::2])]
            assert all(math.isfinite(abs(x)) for x in z)
            key=(idx,j,t);assert key not in raw
            raw[key]=z
    phases=[[cmath.exp(-2j*m.pi*h*j/12)/12 for j in range(12)] for h in orders]
    out={}
    for r in design:
        idx=r['i']
        if (idx,0,0) not in raw:continue
        for pos in (4,5,6,7):
            k=r['indices'][pos]
            y=m.eig(2*m.pi*k/r['N'],r['n'],1)[1];c=y.conjugate()
            V=[]
            for t in times:
                w=[raw[idx,j,t] for j in range(12)]
                V.append([(a[2*pos+1]-c*a[2*pos])/(y-c) for a in w])
            for h,phase in zip(orders,phases):out[idx,pos,h]=[sum(a*b for a,b in zip(v,phase)) for v in V]
    if not partial:assert len(raw)==len(design)*len(times)*12
    return out
def score(partial):
    rows=json.loads(Path('schedule.json').read_text())
    src=forecast();z=load(rows,partial)
    u={(r['n'],r['group'],r['level'],r['gamma'],r['drop']):r['i'] for r in rows}
    result=[];lookup={}
    for r in rows:
        idx=r['i']
        if not r['gamma'] or (idx,4,0) not in z:continue
        group=r['group'];a=r['level'];n=r['n']
        other=lambda group,a,g=.32:u[n,group,a,g,0]
        key=other(group,a);free=other(group,a,0.)
        for pos,h,which in zip(targets,orders,[(0,),(1,2),(3,4,5)]):
            obs=z[idx,pos,h];pred=[sum(src[idx,t][b] for b in which) for t in times]
            paths=[peak(src[idx,t][b] for t in times) for b in which]
            zero=peak(z[free,pos,h]);floor=20*zero
            den=peak(pred);measured=peak(obs)
            err=peak(sub(obs,pred));resolved=den>floor
            q=dict(n=n,group=group,level=a,id=idx,drop=r['drop'],order=h,target=r['indices'][pos],
                   den=den,measured=measured,err=err/den if den else None,peak_abs_error=err,
                   floor=floor,resolved=resolved,passed=err<.05*den if resolved else None,
                   pathpeaks=paths,pred=pack(pred),obs=pack(obs))
            if key!=idx:
                original=lookup[key,h]
                dif=sub(original[1],pred);odif=sub(original[0],obs)
                scale=peak(dif);error=peak(sub(odif,dif))
                q.update(diff_pred=scale,diff_obs=peak(odif),diff_error=error/scale if scale else None,
                         diff_resolved=scale>2*floor,diff_pass=error<.05*scale if scale>2*floor else None)
            else:
                if a==2:
                    x=lookup[other(group,1),h][2]
                    q.update(doubling=measured/x['measured'],d_resolved=x['resolved'] and resolved)
                if group=='base':q.update(perm=peak(z[idx,7,h])/den)
                elif group.startswith('detune'):
                    q.update(wrong=max(peak(z[idx,b,h]) for b in targets if b!=pos)/den)
                elif group in ('reflect','triple'):
                    base=lookup[other('base',a),h]
                    q.update(peak_ratio=measured/base[2]['measured'],pred_ratio=den/base[2]['den'],
                              reflection=peak(sub(obs,base[0]))/base[2]['den'] if group=='reflect' else None)
            lookup[idx,h]=(obs,pred,q)
            result.append(q)
    return result
def summarize(v):
    base=[r for r in v if not r['drop']]
    for name,q in [('full',base),('mask',[r for r in v if r['drop']])]:
        if not q:continue
        a=[x for x in q if x['resolved']]
        print(name,len(q),len(a),'passes',sum(x['passed'] for x in a),'max',max(x['err'] for x in a))
    a=[r for r in v if r.get('diff_resolved')]
    if a:print('differences',len(a),sum(x['diff_pass'] for x in a),max(x['diff_error'] for x in a))
    for k in ['reflection','perm','wrong','doubling','peak_ratio']:
        a=[r[k] for r in base if k in r and r[k] is not None and r['resolved'] and r.get('d_resolved',True)]
        if a:print(k,len(a),min(a),max(a))
    for r in base:
        if r['group']=='base' and r['level']==1:print('base',r['n'],r['order'],r['measured'],r['pathpeaks'])
        if r['group']=='triple' and r['level']==1:print('triple',r['n'],r['order'],r['peak_ratio'],r['pred_ratio'])
if __name__=='__main__':
    partial='--partial' in sys.argv;v=score(partial);summarize(v)
    if not partial:Path('results.json').write_text(json.dumps(v,indent=1,allow_nan=False)+'\n')
