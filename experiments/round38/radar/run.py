"""Causal distance with instrument noise on the six-neighbor nonlinear graph."""
from collections import deque,Counter
from itertools import product
from pathlib import Path
from math import log,sqrt,erfc
import json,random
sites=list(product(range(10),range(10),range(5),range(9)))
N=len(sites)
def idx(x,y,z,w):return ((x%10*10+y%10)*5+z%5)*9+w%9
def relative(i,j):
    x,y,z,w=sites[i]
    a,b,c,d=sites[j]
    return idx(a-x,b-y,c-z-x*(b-y),d-w)
def orbit(i):
    x,y,z,w=sites[i]
    out=[]
    for _ in range(4):
        for s in (1,-1):
            out.extend((idx(x,y,z,s*w),idx(x,-y,-z,s*w)))
        x,y,z=-y,x,z-x*y
    return min(out)
adj=[[idx(x+1,y,z,w),idx(x-1,y,z,w),idx(x,y+1,z+x,w),idx(x,y-1,z-x,w),
      idx(x,y,z,w+1),idx(x,y,z,w-1)] for x,y,z,w in sites]
def bfs(s):
    d=[-1]*N
    count=[0]*N
    count[s]=1
    d[s]=0
    q=deque([s])
    while q:
        i=q.popleft()
        for j in adj[i]:
            if d[j]<0:
                d[j]=d[i]+1
                q.append(j)
            if d[j]==d[i]+1:count[j]+=count[i]
    return d,count
def solve(T,s=0,amp=1.):
    old=[0.]*N
    v=[0.]*N
    v[s]=amp
    rows=[v]
    for _ in range(T):
        old,v=v,[2*x-old[i]+.04*(v[a]+v[b]+v[c]+v[d]+v[e]+v[f]-7*x+(.1*x*log(x*x) if x else 0.))
                 for i,((a,b,c,d,e,f),x) in enumerate(zip(adj,v))]
        rows.append(v)
    return list(zip(*rows))
def onset(trace,sd):
    return next((j for j,y in enumerate(trace) if abs(y)>=5*sd),len(trace))
def fit_threshold(sd,u,d):
    rng=random.Random(2317)
    bins=[Counter() for _ in range(len(u[0])+1)]
    for j in range(1,N):
        for _ in range(2):
            t=onset([v+rng.gauss(0,sd) for v in u[j]],sd)
            bins[t][d[j]]+=1
    return [counter.most_common(1)[0][0] if counter else 8 for counter in bins]

def summarize(err):
    return dict(n=len(err),exact=err.count(0),within_one=sum(abs(x)<=1 for x in err),
                mae=sum(map(abs,err))/len(err))
def bounds(rows,truth):
    lower=[];upper=[];invalid=0;covered=0;target=[]
    for i in range(len(truth)):
        for j in range(i):
            lo=max(abs(a[i]-a[j]) for a in rows)
            hi=min(a[i]+a[j] for a in rows)
            lower.append(lo);upper.append(hi)
            invalid+=lo>hi
            target.append(truth[i][j])
            covered+=lo<=truth[i][j]<=hi
    return dict(n=len(target),invalid=invalid,covered=covered,
                unique_correct=sum(x==a==b for x,a,b in zip(target,lower,upper)),
                mean_width=sum(b-a for a,b in zip(lower,upper))/len(target))
def layouts(d):
    for seed in (593,1072,3576,8340):
        ports=random.Random(seed).sample(range(N),20)
        truth=[[d[relative(i,j)] for j in ports[8:]] for i in ports[8:]]
        links=[[relative(i,j) for j in ports[8:]] for i in ports[:8]]
        yield links,truth

def placements(winners,truth,lookup,d):
    # Fix source zero at the origin and its first receiver at its canonical image.
    orbit_members={}
    for i,key in enumerate(lookup):orbit_members.setdefault(key,set()).add(i)
    choices=[[v if isinstance(v,set) else {v} for v in row] for row in winners]
    base=next(((i,j) for i,row in enumerate(choices) for j,v in enumerate(row) if len(v)==1),None)
    if base is None:return dict(no_anchor=True,unique=0,right=0)
    i,j=base
    choices[0],choices[i]=choices[i],choices[0]
    order=list(range(len(truth)))
    order[j],order[0]=order[0],order[j]
    truth=[[truth[i][j] for j in order] for i in order]
    winners=[[row[j] for j in order] for row in choices]
    def expand(v):return set().union(*(orbit_members[k] for k in v))
    det=[expand(v) for v in winners[0]]
    fixed=next(iter(winners[0][0]))
    det[0]={fixed}
    def reverse(t):
        a,b,c,h=sites[fixed]
        x,y,z,w=sites[t]
        return idx(a-x,b-y,c-z-(a-x)*y,h-w)
    sources=[{reverse(t) for t in expand(row[0])} for row in winners[1:]]
    rng=random.Random(363)
    while True:
        changed=False
        for i,domain in enumerate(sources):
            for j,rec in enumerate(det):
                key=winners[i+1][j]
                # Randomize scan order to avoid traversing contiguous spatial blocks.
                def order(items):
                    z=list(items)
                    if len(z)>50:rng.shuffle(z)
                    return z
                ys=order(rec)
                a={x for x in domain if any(lookup[relative(x,y)] in key for y in ys)}
                xs=order(a)
                b={y for y in rec if any(lookup[relative(x,y)] in key for x in xs)}
                if not a:return dict(inconsistent=True,unique=0,right=0)
                if a!=domain or b!=rec:changed=True
                domain=sources[i]=a
                det[j]=b
        if not changed:break
    unique=right=0
    for i in range(len(det)):
        for j in range(i):
            stream=(d[relative(x,y)] for x in det[i] for y in det[j] if x!=y)
            first=next(stream,None)
            if first is not None and all(q==first for q in stream):
                unique+=1
                right+=truth[i][j]==first
    return dict(inconsistent=False,unique=unique,right=right,
                domains=list(map(len,det)),sources=list(map(len,sources)))

def classify(sd,u,d,lookup,reps,amplitude=1,obs=None):
    rng=random.Random(18424)
    cut=fit_threshold(sd,u,d)
    err=[[],[],[],[],[],[]]
    early=missed=prompt=0
    passive=[];inferred=[];identified=0;soft=[];covered=0;size=0
    for links,truth in layouts(d):
        winners=[];alternatives=[]
        for row in links:
            pred=[];allowed=[]
            for site in row:
                true=d[site]
                noisy=[v+rng.gauss(0,sd) for v in (obs or u)[site]]
                t=onset(noisy,sd)
                early+=t<true
                missed+=t==len(noisy)
                prompt+=t==true
                # One likelihood search over all candidate displacement classes.
                # The withheld-class control excludes all isometric copies of the true pair.
                block=lookup[site]%5
                scores=[]
                for k in reps:
                    s=0.;short=0.
                    for j,(a,b) in enumerate(zip(noisy,u[k])):
                        s+=(a-b)**2
                        if j==24:short=s
                    scores.append((s,k,short))
                val,winner,_=min(scores)
                allowed.append({k for loss,k,_ in scores if loss<=val+20*sd**2})
                covered+=lookup[site] in allowed[-1]
                size+=len(allowed[-1])
                other=min(pair for pair in scores if lookup[pair[1]]%5!=block)[1]
                short=min(scores,key=lambda p:p[2])[1]
                pred.append(winner)
                identified+=winner==lookup[site]
                for errors,value in zip(err,(8,t,cut[t],d[short],d[winner],d[other])):
                    errors.append(value-true)
            winners.append(pred);alternatives.append(allowed)
        passive.append(bounds([[d[k] for k in row] for row in winners],truth))
        inferred.append(placements(winners,truth,lookup,d))
        soft.append(placements(alternatives,truth,lookup,d))
    return dict(sd=sd,amplitude=amplitude,prompt=prompt,early=early,missed=missed,
         soft=soft,covered=covered,size=size,identified=identified,inferred=inferred,estimates=dict(zip(('constant','raw_capped','calibrated_threshold','template_24','template_100','withheld_fold'),map(summarize,err))),passive=passive)

def main():
    d,c=bfs(0)
    u=solve(100)
    lookup=list(map(orbit,range(N)))
    reps=sorted(set(lookup)-{0})
    for i in range(N):
        assert all(x==0. for x in u[i][:d[i]]) and d[i]==d[lookup[i]]
    front=max(abs(y[k]/(.04**k*q)-1) for y,k,q in zip(u,d,c))
    symmetry=max(abs(v-w) for i in range(N) for v,w in zip(u[i],u[lookup[i]]))
    sample=solve(100,1773)
    translation=max(abs(x-y) for i in range(N) for x,y in zip(sample[i],u[relative(1773,i)]))
    assert max(front,symmetry,translation)<1e-10
    min_gap,i,j=min((sqrt(sum((x-y)**2 for x,y in zip(u[i],u[j]))),i,j)
                    for i in reps for j in reps if i<j and d[i]!=d[j])
    out=dict(N=N,shells=dict(sorted(Counter(d).items())),front_error=front,
       min_front=min(y[h] for y,h in zip(u,d)),symmetry=symmetry,translation=translation,templates=len(reps),
       closest=dict(i=i,j=j,di=d[i],dj=d[j],gap=min_gap,
          two_candidate_error={sd:.5*erfc(min_gap/(2*sd*sqrt(2))) for sd in (.001,.01,.05)}))
    out['placements_oracle']=[placements([[lookup[k] for k in row] for row in links],truth,lookup,d) for links,truth in layouts(d)]
    out['passive_oracle']=[bounds([[d[k] for k in row] for row in links],truth) for links,truth in layouts(d)]
    out['rows']=[classify(sd,u,d,lookup,reps) for sd in (.001,.01,.05)]
    out['rows'].append(classify(.01,u,d,lookup,reps,.8,solve(100,amp=.8)))
    assert sum(rec['right'] for rec in out['rows'][1]['soft'])==264
    Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
