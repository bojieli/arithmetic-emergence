from prepare import *
from collections import Counter
import sys
peak=lambda z:max(map(abs,z))
sub=lambda a,b:[x-y for x,y in zip(a,b)]
pack=lambda z:[[x.real,x.imag] for x in z]
orders=[1,3,0,2,4]
def forecast():
    src={}
    for line in Path('forecast.txt').read_text().splitlines():
        v=line.split();assert len(v)==18
        idx,p=map(int,v[:2]);src[idx,p]=[complex(float(x),float(y)) for x,y in zip(v[2::2],v[3::2])]
    return src
def load(design,partial):
    raw={}
    for k in range(4):
        path=Path(f'raw{k}.txt')
        if partial and not path.exists():continue
        for line in path.read_text().splitlines():
            v=line.split();assert len(v)==35
            idx,j,t=map(int,v[:3]);assert 19*k<=idx<19*k+19
            z=[complex(float(x),float(y)) for x,y in zip(v[3::2],v[4::2])]
            assert all(math.isfinite(abs(x)) for x in z)
            key=(idx,j,t);assert key not in raw
            raw[key]=z
    phases={h:[cmath.exp(-2j*m.pi*h*j/12)/12 for j in range(12)] for h in orders}
    out={}
    for r in design:
        idx=r['i']
        if (idx,0,0) not in raw:continue
        for pos in [3,4]:
            k=r['indices'][pos]
            y=m.eig(2*m.pi*k/r['N'],r['n'],1)[1];c=y.conjugate()
            V=[]
            for t in times(r['P']):
                w=[raw[idx,j,t] for j in range(12)]
                V.append([(a[2*pos+1]-c*a[2*pos])/(y-c) for a in w])
            for h in ([1,3] if pos==3 else [0,2,4]):out[idx,h]=[sum(a*b for a,b in zip(v,phases[h])) for v in V]
    if not partial:assert len(raw)==sum(12*len(times(x['P'])) for x in design)
    return out
def score(partial):
    rows=json.loads(Path('schedule.json').read_text());src=forecast();z=load(rows,partial)
    lookup={(r['n'],r['A'],r['name'],r['drop']):r['i'] for r in rows}
    result=[];forecasts={}
    for r in rows:
        idx=r['i']
        if not r['g'] or (idx,1) not in z:continue
        n,A=r['n'],r['A'];q=r['q'];name=r['name']
        ref=lambda group,drop:lookup[n,A,group,drop]
        for h,which in zip(orders,[(1,),(0,),(2,),(3,4),(5,6,7)]):
            obs=z[idx,h];pred=[sum(src[idx,t][b] for b in which) for t in times(r['P'])]
            forecasts[idx,h]=pred
            floor=20*peak(z[ref('free',0),h]);den=peak(pred);err=peak(sub(obs,pred));resolved=den>floor
            result.append(dict(n=n,A=A,name=name,i=idx,h=h,drop=r['drop'],peak=den,floor=floor,
                              measured=peak(obs),resolved=resolved,err=err/den if den else None,
                              passed=err<.05*den if resolved else None,pred=pack(pred),obs=pack(obs)))
    ratios=[];checks=[]
    for r in result:
        if r['drop']:continue
        n,A,h,name=r['n'],r['A'],r['h'],r['name'];q=rows[r['i']]['q']
        ref=lambda group,drop:lookup[n,A,group,drop]
        if h in (2,4):
            def paths(data):
                fc,c2,c3=[data[ref(name,d),h][-1] for d in (0,2*q,3*q)]
                return fc-c3,c3 if h==2 else c3-c2
            a,b=paths(forecasts);x,y=paths(z)
            target=dict(full=91/27,alt=91/27,mixed=91/27,laplacian=3.,edges=2.,alt_raw=91/27)[name]
            resolved=min(abs(a),abs(b))>2*r['floor']
            ratio=x/y if y else None
            ratios.append(dict(n=n,A=A,name=name,h=h,resolved=resolved,pred=pack([a/b])[0],target=target,
                               obs=pack([ratio])[0] if ratio is not None else None,
                               finite=abs(ratio/(a/b)-1) if ratio is not None else None,
                               limit=abs(ratio/target-1) if ratio is not None else None))
        if name=='mixed':
            j=ref('full',0);obs=z[r['i'],h];refobs=z[j,h]
            ratio=obs[-1]/refobs[-1]
            checks.append(dict(n=n,A=A,h=h,resolved=r['resolved'] and peak(forecasts[j,h])>r['floor'],
                               relative=peak(sub(obs,refobs))/peak(refobs),endpoint=abs(ratio-1),
                               ratio=pack([ratio])[0],discriminant=abs(ratio+13/56)))
    return dict(rows=result,ratios=ratios,checks=checks)
def summarize(v):
    for name in ['full','alt','laplacian','edges','mixed','alt_raw']:
        a=[x for x in v['rows'] if x['name']==name and x['resolved']]
        b=[x for x in v['ratios'] if x['name']==name and x['resolved']]
        print(name,len(a),sum(x['passed'] for x in a),max([0]+[x['err'] for x in a]),'ratios',len(b),*[max([0]+[x[k] for x in b]) for k in ('finite','limit')])
    for h in (0,2,4,1,3):
        a=[x for x in v['checks'] if x['resolved'] and x['h']==h]
        print('mixed',h,len(a),*[max([0]+[x[k] for x in a]) for k in ('relative','endpoint','discriminant')])
if __name__=='__main__':
    partial='--partial' in sys.argv;v=score(partial);summarize(v)
    if not partial:Path('results.json').write_text(json.dumps(v,indent=1,allow_nan=False)+'\n')
