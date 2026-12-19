"""Anonymous graph snapshots with persistent but fallible tags. Standard Python 3.10+."""
from pathlib import Path
import itertools,random,collections,statistics,math,json
q=5;K=4;N=q**3*K
s=.90;p=.85;f=.006;alpha=.10
M=(K-1)*q**3*5
def geometry():
    cells=list(itertools.product(range(q),repeat=3));d={v:i for i,v in enumerate(cells)}
    n=len(cells);E=set();space=set();vertical=set();extra=set()
    for i,(x,y,z) in enumerate(cells):
        for t in range(K-1):
            a=t*n+i; vertical.add((a,a+n));E.add((a,a+n))
            for u,v,w in [(x+1,y,z),(x-1,y,z),(x,y+1,z+x),(x,y-1,z-x)]:
                b=d[(u%q,v%q,w%q)]+t*n
                space.add((min(a,b),max(a,b)));E.add((a,b+n))
            extra.add((a,d[(x,y,(z+1)%q)]+(t+1)*n))
    assert len(E)==M and len(space)==750 and not E&extra
    return E,space,vertical,extra
def recover(pairs):
    E=collections.defaultdict(set);pred=collections.defaultdict(set)
    for a,b in pairs:E[a].add(b);pred[b].add(a)
    same=set();neighbors=set()
    for a,bs in E.items():
        cert=[b for b in bs if sum(len(bs&E[x])-1 for x in pred[b] if x!=a)>=2]
        if len(cert)==1:
            b=cert[0];same.add((a,b))
            for x in pred[b]-{a}:neighbors.add((min(a,x),max(a,x)))
    return neighbors,same
def threshold(r):
    lo=s*s*p*(1-alpha)**2
    ghost=alpha/(N-1)+(2*alpha-alpha**2)*5/(N-3)
    hi=s*s*(f+(p-f)*ghost)
    C=lambda t,k:math.comb(r,k)*t**k*(1-t)**(r-k)
    cuts=[]
    for k in range(1,r+1):
        fn=M*math.fsum(C(lo,i) for i in range(k))
        fp=(N*(N-1)-M)*math.fsum(C(hi,i) for i in range(k,r+1))
        cuts.append((fn+fp,k,fn,fp))
    val,k,fn,fp=min(cuts)
    return dict(votes=k,expected_misses_max=fn,expected_false_max=fp,failure_max=min(1.,val),true_min=lo,false_max=hi)
def relabel(rng,rate):
    t=list(range(N));rng.shuffle(t);out=list(range(N))
    for x,y in zip(t[::2],t[1::2]):
        if rng.random()<rate:out[x]=y;out[y]=x
    return out
def apply(E,z,undirected=False):
    if undirected:return {(min(z[i],z[j]),max(z[i],z[j])) for i,j in E}
    return {(z[i],z[j]) for i,j in E}
def trial(seed,mode,sizes,cuts):
    rng=random.Random(seed);E,S,V,H=geometry()
    tags=list(range(N));rng.shuffle(tags)
    fixed=relabel(rng,alpha) if mode=='fixed' else list(range(N))
    noisy=E|H if mode=='shortcut' else E
    arrows=sorted(noisy)
    target=apply(E,tags);truth=apply(S,tags,True);vs=apply(V,tags)
    votes=collections.Counter();out={}
    for r in range(1,max(sizes)+1):
        if mode=='fresh':
            z=list(range(N));rng.shuffle(z)
        elif mode=='fixed':z=fixed
        else:z=relabel(rng,alpha)
        ids=[tags[j] if rng.random()<s else -1 for j in z]
        for u,v in arrows:
            a=ids[u];b=ids[v]
            if a>=0 and b>=0 and rng.random()<p:votes[a,b]+=1
        # Geometric skips simulate i.i.d. Bernoulli(f) on ordered candidate pairs.
        x=-1;logfail=math.log1p(-f)
        while True:
            x+=1+int(math.log1p(-rng.random())/logfail)
            if x>=N*N:break
            i,j=divmod(x,N)
            if i!=j and (i,j) not in noisy and ids[i]>=0 and ids[j]>=0:votes[ids[i],ids[j]]+=1
        if r in sizes:
            k=cuts[r]['votes']
            est={e for e,num in votes.items() if num>=k}
            adj,matches=recover(est)
            if est==target:assert adj==truth and matches==vs
            out[r]=dict(space_recall=len(adj&truth)/len(truth),space_false=len(adj-truth),
                        space_exact=int(adj==truth),identity_recall=len(matches&vs)/len(vs),
                        dependencies_exact=int(est==target),missed=len(target-est),false=len(est-target),
                        fixed_tag_exact=int(adj==apply(S,[tags[j] for j in fixed],True)))
    return out
def main():
    sizes=(1,4,8,16,24,32,48,64);cuts={r:threshold(r) for r in sizes}
    output={'q':q,'K':K,'N':N,'s':s,'p':p,'f':f,'alpha':alpha,'cuts':cuts,'seed':981134}
    for j,mode in enumerate(['iid','fixed','shortcut','fresh']):
        subset=sizes if mode=='iid' else (64,)
        n=40 if mode=='iid' else 12
        data=[trial(981134+300*j+i,mode,subset,cuts) for i in range(n)]
        res={}
        for r in subset:
            d={'graphs':n}
            for key in data[0][r]:
                values=[x[r][key] for x in data]
                d[key]=dict(mean=statistics.mean(values),se=statistics.stdev(values)/math.sqrt(n))
            res[r]=d
            print(mode,r,cuts[r]['votes'],round(cuts[r]['failure_max'],6),*[k+'='+str(round(v['mean'],5)) for k,v in d.items() if k!='graphs'],flush=True)
        output[mode]=res
    assert output['iid'][64]['space_exact']['mean']>.90
    assert output['fixed'][64]['fixed_tag_exact']['mean']>.90
    assert output['shortcut'][64]['space_false']['mean']>0
    assert output['fresh'][64]['space_recall']['mean']==0
    Path(__file__).with_name('results.json').write_text(json.dumps(output,indent=2)+'\n')
if __name__=='__main__':main()
