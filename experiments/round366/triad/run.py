import json,math,sys
from pathlib import Path
from collections import defaultdict
plan=json.load(open('plan.json'));pred=json.load(open('forecast.json'))
P=16384
times={0}|{2**j for j in range(15)}|{512*j for j in range(1,33)}
def load():
    data=defaultdict(dict)
    for t in range(8):
        for line in Path(f'raw{t}.txt').read_text().splitlines():
            fields=line.split();assert len(fields)==15
            i,j,T=map(int,fields[:3]);z=list(map(float,fields[3:]))
            assert i//5==t and 0<=j<12 and T not in data[i,j] and all(map(math.isfinite,z))
            data[i,j][T]=z
    assert len(data)==480 and all(set(x)==times for x in data.values())
    return data
def summarize(data):
    work={}
    for i,d in enumerate(plan):
        rows=[];den=d['Q']
        for h in range(6):
            a,b=[data[i,2*h+j] for j in range(2)]
            w=[((u-v)-(x-y))/(2*den) for u,v,x,y in zip(a[P][:7],a[0][:7],b[P][:7],b[0][:7])]
            vals=[w[k] for k in (3,4,1)]
            actions=[x/y for x,y in zip(vals,d['angles'])]
            z=dict(phase=h*30,values=vals,action=actions,all=sum(w[:6]),interaction=w[6],target=pred[i][h])
            rows.append(z)
        work[i]=rows
    tests=[];details={}
    for i,d in enumerate(plan):
        ident=d['label'];name=d['name'];z=work[i]
        ref=pred[i][0]
        folded=d['e']<0
        theta=math.tau if folded else 0
        floor=[20*max(abs(a['values'][j]) for a in work[5*ident+3]) for j in range(3)]
        details[f'{ident}-{name}']=z
        if name=='null':continue
        ratios=[max(abs(a['values'][j]) for a in z)/max(abs(a['values'][j]) for a in work[5*ident]) for j in range(3)]
        for h,a in enumerate(z):
            v=a['values'];w=a['target']['work'];J=a['action']
            err=[abs((x-y)/b) for x,y,b in zip(v,w,ref['work'])]
            spread=(max(J)-min(J))/abs(ref['flux'])
            action_resolved=[abs(x)>floor[j] for j,x in enumerate(v)]
            keep=abs(a['target']['flux'])>.25*abs(ref['flux'])
            a.update(errors=err,spread=spread,resolved=action_resolved,keep=keep)
            if keep and J[2]:
                a.update(ratio=sum(v)/J[2],ratio_all=a['all']/J[2],to_q=a['all']/v[2])
            elif keep:raise ValueError('zero q action in ratio test')
        waves=[a for a in z if a['keep']]
        result=dict(label=ident,name=name,folded=folded,q=d['q'],k=d['k'],floor=floor,
                    max_error=max(max(a['errors']) for a in z),max_spread=max(a['spread'] for a in z),
                    ratios=ratios,triplet=max(abs(a['ratio']-theta) for a in waves),
                    complete=max(abs(a['ratio_all']-theta) for a in waves),
                    unresolved=sum(3-sum(a['resolved']) for a in waves),
                    zero_unresolved=3-sum(z[3]['resolved']),primary=z[0]['ratio_all'],to_q=z[0]['to_q'])
        tests.append(result)
    return dict(tests=tests,details=details,
            Q_error=max(abs(sum(v[0][:6])/plan[i]['Q']-1.0001) for (i,j),v in data.items()),
            max_field=max(w[11] for v in data.values() for w in v.values()))
def checks(v):
    print('launch discrepancy, field',v['Q_error'],v['max_field'])
    a=[x for x in v['tests'] if x['name']!='static']
    for f in (True,False):
        rows=[x for x in a if x['folded']==f]
        print('folded',f,'count',len(rows))
        for k in ('max_error','max_spread','triplet','complete'):
            print(k,max(x[k] for x in rows),sum(x[k]>.05 for x in rows))
        print('unresolved',sum(x['unresolved'] for x in rows),'zero unresolved',sum(x['zero_unresolved'] for x in rows))
        s=[u for x in v['tests'] if x['folded']==f and x['name']=='static' for u in x['ratios']]
        print('static',min(s),max(s))
        for x in rows:
            if x['name']=='driven':print(x['label'],x['q'],x['primary'],x['to_q'])
    fail=[]
    for x in a:
        for row in v['details'][f"{x['label']}-{x['name']}"]:
            if max(row['errors'])>.05 or row['spread']>.05:fail.append((x['label'],x['name'],row['phase']))
    print('errors',fail)
if __name__=='__main__':
    v=summarize(load());checks(v)
    json.dump(v,open('results.json','w'),indent=1,allow_nan=False)
