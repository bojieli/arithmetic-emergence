"""Recover ordering from local timestamps and pairwise signal logs."""
import json,math,random
from pathlib import Path
N=12
xy=[(x,y) for y in range(3) for x in range(4)]
edges=[(i,j) for i in range(N) for j in range(i+1,N) if math.dist(xy[i],xy[j])<1.5]
D=[math.dist(xy[i],xy[j]) for i,j in edges]
rng=random.Random(20261213)
offsets=[rng.uniform(-20,20) for _ in xy]
g=[.18*x-.12*y for x,y in xy]
# Unit square circulation, oriented 0->1->5->4->0.
loop={(0,1):1,(1,5):1,(4,5):-1,(0,4):-1}
asym={
 'symmetric':[0. for _ in edges],
 'gradient':[g[j]-g[i] for i,j in edges],
 'circulation':[.2*loop.get(e,0) for e in edges],
 'mixed':[.50*(g[j]-g[i])+.13*loop.get((i,j),0) for i,j in edges]}
for a in asym.values():assert max(abs(z)/d for z,d in zip(a,D))<=.25
def clean(beta,asymmetry):
    return [(d+a+beta[j]-beta[i],d-a-beta[j]+beta[i]) for (i,j),a,d in zip(edges,asymmetry,D)]
gauge=[b+h for b,h in zip(offsets,g)]
residual=max(abs(a-b) for uv,wz in zip(clean(offsets,asym['gradient']),clean(gauge,asym['symmetric'])) for a,b in zip(uv,wz))
assert residual<1e-12
def fit(skew):
    M=[[0.]*N for _ in range(N-1)]
    for z,(i,j) in zip(skew,edges):
        for k,s in [(i,-1),(j,1)]:
            if k:
                M[k-1][-1]+=s*z
                M[k-1][k-1]+=1.
                if i:M[k-1][i+j-k-1]-=1.
    for i in range(N-1):
        M[i]=[x/M[i][i] for x in M[i]]
        for j in range(N-1):
            if i!=j:M[j]=[x-M[j][i]*y for x,y in zip(M[j],M[i])]
    b=[0.]+[row[-1] for row in M]
    return b,math.sqrt(sum((b[j]-b[i]-z)**2 for z,(i,j) in zip(skew,edges))/len(edges))
def constraints(bounds,cap):
    # all possible offset increments from every pair of simultaneous directional constraints
    U=[[0 if i==j else math.inf for j in range(N)] for i in range(N)]
    for (i,j),(l,r,s,t) in zip(edges,bounds):
        assert l+s>0
        U[i][j]=((1+cap)*r-(1-cap)*s)/2
        U[j][i]=((1+cap)*t-(1-cap)*l)/2
    for k in range(N):
        for i in range(N):
            for j in range(N):
                if U[i][k]+U[k][j]<U[i][j]-1e-12:U[i][j]=U[i][k]+U[k][j]
    if min(U[i][i] for i in range(N))< -1e-9:return None
    return U
def score(beta,U,dt):
    naive=clear=wrong=0
    for i in range(N):
        for j in range(N):
            if i==j:continue
            recorded=dt+offsets[j]-offsets[i]
            naive+=recorded<beta[j]-beta[i]
            if U:
                clear+=recorded>U[i][j]+1e-10
                wrong+=recorded< -U[j][i]-1e-10
    return [naive,clear,wrong]
out=[]
for eps,reps in [(0.,1),(.02,1),(.02,8),(.02,64)]:
    for model,a in asym.items():
        rng=random.Random(20261213)
        n=1 if not eps else 100
        for eta in [0.,.25,1.]:
            rng.seed(20261213)
            total={dt:[0,0,0] for dt in [.05,.2,.5,1.,2.,5.]}
            count=0;loss=0;off=0
            for _ in range(n):
                skew=[];bounds=[]
                for u,v in clean(offsets,a):
                    x=[u+rng.uniform(-eps,eps) for _ in range(reps)]
                    y=[v+rng.uniform(-eps,eps) for _ in range(reps)]
                    skew.append((sum(x)-sum(y))/(2*reps))
                    bounds.append((max(x)-eps,min(x)+eps,max(y)-eps,min(y)+eps))
                b,r=fit(skew)
                U=constraints(bounds,eta)
                loss+=r*r;off+=sum(((b[i]-b[j])-(offsets[i]-offsets[j]))**2 for i in range(N) for j in range(i))/(N*(N-1)/2)
                if U:count+=1
                if eta>=.25 or model=='symmetric':
                    assert U and all(offsets[j]-offsets[i]<=U[i][j]+1e-9 for i in range(N) for j in range(N))
                for dt in total:
                    e=score(b,U,dt)
                    if eta>=.25 or model=='symmetric':assert not e[2]
                    total[dt]=[a+b for a,b in zip(total[dt],e)]
            metrics={k:[v[0]/(132*n),*((x/(132*count) if count else None) for x in v[1:])] for k,v in total.items()}
            if reps==8 and eta!=1.:print(model,eta,count,math.sqrt(loss/n),math.sqrt(off/n),metrics)
            out.append(dict(error_bound=eps,repeats=reps,model=model,cap=eta,networks=n,feasible=count,cycle_rms=math.sqrt(loss/n),pair_offset_rms=math.sqrt(off/n),rates=metrics))
Path(__file__).with_name('results.json').write_text(json.dumps(dict(gauge_error=residual,n_edges=len(edges),positions=xy,labels=['naive_reversed','certified_correct','certified_wrong'],results=out),indent=2)+'\n')
