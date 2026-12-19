from decimal import Decimal as D,getcontext
from launch import times,args
from pathlib import Path
import json,hashlib,math
getcontext().prec=45
AB=range(-2,3)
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
def history(d):
    runs={}
    for line in Path(f'history{d}.txt').read_text().splitlines():
        axis,a,b,k,*u=line.split()
        assert len(u)==12 and int(axis)==d
        runs[int(a),int(b),int(k)]=list(map(D,u))
    assert len(runs)==156
    out=[]
    for i,t in enumerate(times):
        for j,name in enumerate(('moving','fixed')):
            index=2*i+j
            def conn(a,b,k):
                return float(runs[a,b,k][index]-runs[a,9,0][index]-runs[9,b,k][index]+runs[9,9,0][index])
            data={(a,b):[conn(a,b,k) for k in range(5)] for a in AB for b in AB}
            row=dict(axis=d,tick=t,aperture=name,absolute=evaluate(data,True),signed=evaluate(data,False),responses=[data[a,b] for a in AB for b in AB])
            out.append(row)
            print(d,t,name,row['absolute']['correct'],row['absolute']['nonzero'],row['signed']['correct'],row['absolute']['minimum_gap'])
    return out
if __name__=='__main__':
    data=[];sha={}
    for d in range(3):
        file=Path(f'history{d}.txt')
        if file.exists():
            sha[file.name]=hashlib.sha256(file.read_bytes()).hexdigest()
            data.extend(history(d))
    Path('results.json').write_text(json.dumps(dict(sha256=sha,order='a outer b inner both -2 through 2, then k=0..4',runs=data),indent=1)+'\n')
