"""Exact enumeration on a seven-site clock ring, global rotation quotiented.
Re-run with python3 ring.py. Python 3.10+, standard library only.
"""
from itertools import product
from collections import Counter, defaultdict
import json, csv
from pathlib import Path
BASE=Path(__file__).parent
N=7
K=N//2
def gradient(s):
    return tuple((s[(j+1)%N]-s[j]+K)%N-K for j in range(N))
def wind(d):
    assert sum(d)%N==0
    return sum(d)//N
def twist(s,sign=1):
    return tuple((v+sign*j)%N for j,v in enumerate(s))
def signature(d):
    return tuple(d.count(x) for x in range(-K,K+1))
def main():
    pairs=Counter()
    targets=defaultdict(Counter)
    targets2=defaultdict(Counter)
    stats=Counter()
    sources=set()
    sample={}
    for rest in product(range(N),repeat=N-1):
        s=(0,)+rest
        d=gradient(s)
        w=wind(d)
        nxt=twist(s)
        assert twist(nxt,-1)==s
        v=wind(gradient(nxt))
        rev=wind(gradient(twist(s,-1)))
        k=d.count(K)
        assert v==w+1-k and rev==w-1+d.count(-K)
        assert wind(gradient(tuple((x+1)%N for x in s)))==w
        assert wind(gradient(s[::-1]))==-w
        stats['states']+=1
        stats['forward_exact']+=v==w+1
        stats['reverse_exact']+=rev==w-1
        if max(map(abs,d))<K:
            stats['safe']+=1
            assert rev==w-1 and v==w+1
        if max(d)==K and k==1:
            stats['one_slip']+=1
            assert v==w
        if not any(d):sample['flat']=[s,d,w,nxt,v]
        if s==(0,3,3,3,3,3,3):sample['jump']=[s,d,w,nxt,v]
        pairs[w,v]+=1
        targets[w][v]+=1
        targets2[w,k][v]+=1
        if w==0:
            stats['zero']+=1
            stats['zero_exact']+=v==1
        h=signature(d)
        sources.add(h)
    # Every histogram rotates deterministically, so one representative suffices.
    all_traces={}
    for h in sources:
        d=tuple(a for a,n in enumerate(h,-K) for _ in range(n))
        s=tuple(sum(d[:i])%N for i in range(N))
        assert signature(gradient(s))==h
        initial=s
        obs=[]
        for _ in range(N):
            obs.append(wind(gradient(s)))
            s=twist(s)
        assert initial==s
        assert tuple(obs) not in all_traces
        all_traces[tuple(obs)]=h
    stats['histograms']=len(sources)
    stats['readout_only_best_correct']=sum(max(c.values()) for c in targets.values())
    stats['ambiguous_w']=sum(len(c)>1 for c in targets.values())
    stats['one_step_classes']=len(targets2)
    stats['with_slip_class_best_correct']=sum(max(c.values()) for c in targets2.values())
    assert stats['with_slip_class_best_correct']==N**(N-1)
    stats['trace_classes_by_length']=[len({t[:l] for t in all_traces}) for l in range(1,N+1)]
    with (BASE/'transition.csv').open('w',newline='') as f:
        writer=csv.writer(f);writer.writerow(['w','next_w','states'])
        for (w,v),num in sorted(pairs.items()):writer.writerow([w,v,num])
    raw={'counts':dict(stats),'witnesses':sample}
    (BASE/'results.json').write_text(json.dumps(raw,indent=2)+'\n')
    print(raw)
if __name__=='__main__':main()
