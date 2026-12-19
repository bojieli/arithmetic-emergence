"""Inverse distance by dictionary fitting. Python 3.9+, stdlib."""
from collections import defaultdict, Counter
from math import sqrt,dist,exp,log
from pathlib import Path
import json,random
if not __debug__:raise RuntimeError('assertions required')
O=(0,0,0)
R=12
W=16
SIG=2**-12
Z=5.5
from bisect import bisect_left
def ball():
    d={O:0}
    frontier={O}
    for i in range(1,R+1):
        frontier={q for x,y,z in frontier for q in
                  ((x+1,y,z),(x-1,y,z),(x,y+1,z+x),(x,y-1,z-x)) if q not in d}
        d.update(dict.fromkeys(frontier,i))
    return d

def traces(d,ax=16,ay=16):
    # Exact numerator of 64^t u_t. Sites in matrix coordinates z=w+xy.
    data={p:[] for p in d}
    old={};now={O:1}
    for i in range(W+1):
        for (x,y,z),v in data.items():v.append(now.get((x,y,z-x*y),0)/64**i)
        if i==W:break
        nxt=defaultdict(int)
        for (x,y,w),v in now.items():
            nxt[x,y,w]+=(128-2*ax-2*ay)*v
            nxt[x+1,y,w-y]+=ax*v
            nxt[x-1,y,w+y]+=ax*v
            nxt[x,y+1,w]+=ay*v
            nxt[x,y-1,w]+=ay*v
        for p,v in old.items():nxt[p]-=64**2*v
        old,now=now,nxt
    for p,r in d.items():
        assert not any(data[p][:r]) and data[p][r]>0
    return {p:tuple(v) for p,v in data.items()}
def dictionary(d,t,drop=False):
    bank=sorted(set((t[p],r) for p,r in d.items() if r))
    omitted=set()
    if drop:
        candidates=[a for a in bank if a[1]>=9]
        random.Random(730).shuffle(candidates)
        omitted={w for w,_ in candidates[::3]}
        bank=[(w,r) for w,r in bank if w not in omitted]
    bank.sort(key=lambda a:a[0][-1])
    return bank, [w[-1] for w,r in bank], omitted

def infer(model,q):
    bank,last,_=model
    # Prune only by certified lower bound in one coordinate.
    i=bisect_left(last,q[-1])
    best=(float('inf'),0)
    for rg in (range(i,len(bank)),range(i-1,-1,-1)):
        for j in rg:
            if abs(q[-1]-last[j])>best[0]:break
            w,r=bank[j]
            best=min(best,(dist(q,w),r))
    return best

def classify(d,signal,model,n,hold=False):
    rng=random.Random(93119)
    sd=SIG/sqrt(n)
    results=Counter()
    conf=defaultdict(Counter)
    joint=Counter()
    for p,r in sorted(d.items()):
        if r<9:continue
        q=tuple(a+sd*rng.gauss(0,1) for a in signal[p])
        if hold and signal[p] not in model[2]:continue
        hit=next((i for i,a in enumerate(q) if a>=Z*sd),None)
        err,est=infer(model,q)
        if results['total']<12:
            assert (err,est)==min((dist(q,w),b) for w,b in model[0])
        conf[r][est]+=1
        joint[str(int(est==r))+str(int(hit==r))]+=1
        results['total']+=1
        results['hit']+=hit==r
        results['fit']+=est==r
        results['abs_error']+=abs(est-r)
        results['rejected']+=err>8*sd
        results['wrong_accepted']+=err<=8*sd and est!=r
    k=results['total']
    return dict(n=n,sites=k,first=results['hit']/k,fit=results['fit']/k,
                mae=results['abs_error']/k,reject=results['rejected']/k,
                wrong_accepted_all=results['wrong_accepted']/k,fit_hit_pairs=joint,confusion=conf,
                simultaneous_margin=sqrt(2*log(40*12)/k))

def main():
    d=ball()
    u=traces(d);v=traces(d,ay=15)
    correct=dictionary(d,u);miss=dictionary(d,u,True);alt=dictionary(d,v)
    assert len(d)==8871 and len(correct[0])==697 and len(alt[0])==1287
    # Controlled one-step neighbor calibration on integer grid of coefficients.
    rng=random.Random(7121)
    measured=[v[p][1]+SIG*rng.gauss(0,1) for p in [(1,0,0),(0,1,0)]]
    assert [round(a*64) for a in measured]==[16,15]
    out=dict(calibration=measured,templates=[len(b[0]) for b in [correct,miss,alt]],
             omitted_shapes=len(miss[2]),gate_null_bound=exp(-(64-17-17*log(64/17))/2))
    for name,source,model,hold in [('matched',u,correct,False),('wrong_Y',v,correct,False),
                                    ('recalibrated',v,alt,False),('omitted',u,miss,True)]:
        noiseless=Counter()
        example=None
        for p,r in sorted(d.items()):
            if r<9 or hold and source[p] not in model[2]: continue
            err,est=infer(model,source[p])
            noiseless['tested']+=1
            noiseless['wrong']+=int(est!=r)
            if est!=r and example is None:example=dict(position=p,true=r,fit=est,residual=err)
        out[name+'_clean']=dict(noiseless,example=example)
        rows=[]
        for n in [1,4096,262144]:
            row=classify(d,source,model,n,hold)
            rows.append(row)
            print(name,n,row['sites'],*(round(row[k],6) for k in ['first','fit','mae','reject','wrong_accepted_all','simultaneous_margin']),flush=True)
        out[name]=rows
    Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
