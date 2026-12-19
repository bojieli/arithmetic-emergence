"""Position-resolved connected response. Input history block order is specified in the report."""
import json,math,hashlib
from launch import args,times
from pathlib import Path
AB=range(-2,3)
names=('whole','moving5','fixed5','mirror5','legacy5','moving','fixed','mirror')
def evaluate(data,absolute):
    hits=zero=wrong=blank=0;peak=[];gaps=[];winner={}
    for k,q in data.items():
        q=list(map(abs,q)) if absolute else q
        rank=sorted(range(5),key=lambda i:-q[i])
        gap=q[rank[0]]-q[rank[1]]
        gaps.append(gap)
        peak.append(q[rank[0]])
        winner[k]=rank[0] if gap>1e-12 else None
    for (a,b),w in winner.items():
        ref=winner[0,b]
        if ref is None or w is None:blank+=1
        elif (w-ref-a*b)%5:wrong+=1
        elif a*b==0:zero+=1
        else:hits+=1
    return dict(correct=zero+hits,nonzero=hits,zero=zero,wrong=wrong,abstain=blank,peak_range=[min(peak),max(peak)],minimum_gap=min(gaps),winners=[winner[a,b] for a in AB for b in AB])
def read(file,d,blank):
    raw={}
    for line in file.read_text().splitlines():
        axis,no,a,b,k,*y=map(float,line.split())
        assert axis==d and no==blank and len(y)==144 and all(map(math.isfinite,y))
        assert all(y[j]>=y[j+1]-1e-13 and y[j+1]>=-1e-14 for j in range(1,len(y),3))
        raw[int(a),int(b),int(k)]=y
    assert len(raw)==125
    return raw
def analyze(d,blank,raw):
    rows=[];pt=args(d,blank);err=0
    prior=json.load(open('../passage/results.json'))['runs']
    for j,t in enumerate(times):
        dist=.2*math.hypot(pt[4+2*j]-pt[1],pt[5+2*j]-pt[2])
        if t>=100:assert dist>5 and 2*dist<30
        origin=j*24
        denominator=math.fsum(x[origin+1] for x in raw.values())
        total_internal=math.fsum(x[origin+2] for x in raw.values())
        for m,name in enumerate(names):
            i=origin+3*m
            data={(a,b):[raw[a,b,k][i] for k in range(5)] for a in AB for b in AB}
            norm={(a,b):[math.sqrt(raw[a,b,k][i+1]) for k in range(5)] for a in AB for b in AB}
            num=math.fsum(x[i+1] for x in raw.values())
            internal=math.fsum(x[i+2] for x in raw.values())
            row=dict(axis=d,blank=blank,tick=t,name=name,travel=dist,square=num,share=num/denominator,internal_fraction=internal/num if num else None,
                internal_share=internal/total_internal if total_internal else None,
                absolute=evaluate(data,True),l2=evaluate(norm,True),signed=evaluate(data,False))
            rows.append(row)
            if name in ('moving5','legacy5') and not blank:
                src=next(a for a in prior if a['axis']==d and a['tick']==t and a['aperture']==('moving' if name=='moving5' else 'fixed'))
                err=max(err,max(abs(u-v) for entry,hit in zip(data.values(),src['responses']) for u,v in zip(entry,hit)))
                if t==3:assert row['absolute']['correct']==25
        if t>=100:
            z=rows[-3:]
            assert sum(a['share'] for a in z)<=1.00000000001
            print(d,blank,t,*[(a['name'],a['absolute']['correct'],a['l2']['correct'],round(a['share'],6)) for a in z])
    return rows,err
if __name__=='__main__':
    out={'sha256':{},'runs':[],'replay_error':{},'verdicts':[]}
    for no in (0,1):
        for d in range(3):
            file=Path(('blank' if no else 'wave')+str(d)+'.txt')
            if not file.exists():continue
            out['sha256'][file.name]=hashlib.sha256(file.read_bytes()).hexdigest()
            rows,error=analyze(d,no,read(file,d,no))
            out['runs']+=rows
            if not no:out['replay_error'][d]=error
    index={(a['axis'],a['blank'],a['tick'],a['name']):a for a in out['runs']}
    for d in range(3):
        if (d,1,120,'moving') not in index:continue
        for rule in ('absolute','l2'):
            stats=[]
            for t in (100,120):
                m=index[d,0,t,'moving']
                bound=max(index[d,j,t,s]['share'] for j,s in ((0,'fixed'),(0,'mirror'),(1,'moving')))
                stats.append(dict(tick=t,correct=m[rule]['correct'],share=m['share'],control_max=bound,passed=m[rule]['correct']==25 and m['share']>=.10 and m['share']>2*bound))
            out['verdicts'].append(dict(axis=d,rule=rule,checks=stats,passed=all(z['passed'] for z in stats)))
    print('replay error',out['replay_error'])
    Path('results.json').write_text(json.dumps(out,indent=1)+'\n')
