from phasecheck import *
def closest(x):return (1 if x>=0 else -1)*floor(abs(x)+.5)
def weigh(h,trial,rest,start,x,v,b=0.):
    r=round(4/h)
    positions=[x+v*(j-start)/10+b*sin(pi*(j-start)/(393-start)) for j in range(start,394)]
    values=[];margins=[]
    for t,pos in enumerate(positions,start):
        k=closest(pos/h)
        assert abs(k)<=r
        z=trial[t]
        samples=(*z[k],*rest[t][0])
        low=min(samples);values.append(samples)
        edge=min(r+1-abs(k),min([abs(i-k)for i,row in z.items()if min(row)<=.5],default=2*r+1))
        margins.append(edge if min(rest[t][0])>.5 else 0)
    counts=[sum(min(q)>.5 for q in values)]
    floors=list(map(min,zip(*values)))
    return dict(worst=floors,minimum=min(floors),admitted=counts[0],n=len(values),first_failing_steps=min(margins),
        sampled_radius=(min(margins)-1)*h if min(margins)else None)
def metrics(h,trial,rest,registration,causal,fit):
    out=dict(origin=weigh(h,trial,rest,294,0.,0.))
    for j,q in enumerate(registration):
        e=q['estimate']
        if 'fail'in e or 'error'in q:continue
        out['line'+str(j)]=weigh(h,trial,rest,294+j*10,e['x'],e['v'])
        if j==0 and fit.get('modified'):
            b=fit['bend']*(1 if e['v']>=0 else -1)
            out['bend']=weigh(h,trial,rest,294,e['x'],e['v'],b)
    for j,q in enumerate(causal):
        if 'error'in q:continue
        out['wire'+str(j)]=weigh(h,trial,rest,304+j*10,q['x0'],q['pilot']['v'])
        if 'floor'in q:assert abs(q['floor']-out['wire'+str(j)]['minimum'])<1.e-10
    return out
def load_tables(c,n,free):
    if free:
        p=Path(n+'.axial')
        if not p.exists():return None
        rows=[json.loads(q)for q in p.read_text().splitlines()]
        if len(rows)<100:return None
        assert [q['j']for q in rows]==list(range(294,394))
        return ({q['j']:{i-160:w for i,w in enumerate(q['sums'])} for q in rows},
            dict(denom=max(q['denom']for q in rows),diff=max(q['diff']for q in rows)))
    d=row_data(c,n,False)
    return {t:q[2]for t,q in d.items()},{}
def batch(label):
    free=label=='free'
    groups=[jobs(4)]if free else [small(4)]if label=='active'else [jobs(j)for j in range(4)]
    refs={};scores={};checks={}
    reg=json.loads(Path('register'+label+'.json').read_text())
    route=json.loads(Path('causal'+label+'.json').read_text())['cases']
    fits=json.loads(Path('variation'+label+'.json').read_text())
    for cases in groups:
        for n,c in cases.items():
            if not free and not Path(n+'.txt').exists():continue
            if c['velocity']and n not in reg:continue
            value=load_tables(c,n,free)
            if not value:continue
            trial,checks[n]=value
            if not c['velocity']:
                refs[n]=trial;continue
            rest=refs[f"d{c['d']}L{c['period']}restp0g{round(c['gamma']*1000)}"]
            a=scores[n]=metrics(c['h'],trial,rest,reg[n],route[n],fits[n]['adversary'])
            print(n,' '.join(f"{k} {z['minimum']:.5f} ±{z['sampled_radius']}"for k,z in a.items()))
    return dict(checks=checks,scores=scores)
if __name__=='__main__':
    for label in sys.argv[1:]:
        Path('paths'+label+'.json').write_text(json.dumps(batch(label),allow_nan=False,indent=1)+'\n')
