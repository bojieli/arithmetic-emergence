from pathlib import Path
from collections import deque,defaultdict
import math,itertools,subprocess,tempfile,json
home=Path(__file__).resolve().parent
sites=list(itertools.product(range(10),range(10),range(5),range(9)))
def site(x,y,z,w):return ((x%10*10+y%10)*5+z%5)*9+w%9
adj=[[site(x+1,y,z,w),site(x-1,y,z,w),site(x,y+1,z+x,w),site(x,y-1,z-x,w),
      site(x,y,z,w+1),site(x,y,z,w-1)] for x,y,z,w in sites]
def bfs():
    d=[-1]*4500
    count=[0]*4500
    queue=deque([0])
    d[0]=0
    count[0]=1
    while queue:
        i=queue.popleft()
        for j in adj[i]:
            if d[j]<0:d[j]=d[i]+1;queue.append(j)
            if d[j]==d[i]+1:count[j]+=count[i]
    return d,count
def test():
    d,n=bfs()
    with tempfile.TemporaryDirectory() as tmp:
        exe=str(Path(tmp)/'graph')
        subprocess.run(['c++','-O3','-std=c++17',str(home/'local.cpp'),'-o',exe],check=True)
        lines=iter(subprocess.check_output([exe],text=True).splitlines())
    results=[]
    for line in lines:
        _,m,s,T,*stats=line.split()
        row=dict(mode=int(m),secant=bool(int(s)),steps=int(T))
        row.update(dict(zip(('initial','drift','flux','peak','one_back','round_trip','iterations','fallbacks','residual'),map(float,stats))))
        print(row,flush=True)
        assert 0<row['initial']<30
        if row['secant']:assert row['drift']<1.e-11 and row['flux']<1.e-11
        if int(m)<2:
            tr=[list(map(float,next(lines).split())) for _ in d]
            ons,y,t=zip(*tr)
            assert list(ons)==d
            amp=[1.,1.e-3][int(m)]
            ratios=[b/(amp*.04**k*c) for b,k,c in zip(y,d,n)]
            err=0
            for i in range(1,len(d)):
                lhs=y[i]*(1+(.002*(1-2*math.log(y[i])) if int(s) else 0.))
                rhs=.04*sum(y[j] for j in adj[i] if d[j]==d[i]-1)
                err=max(err,abs(lhs/rhs-1))
            assert err<1e-12
            row.update(max_front_residual=err,prompt=sum(a==b for a,b in zip(d,t)),delayed=sum(a<b for a,b in zip(d,t)),missed=t.count(-1))
            classes=defaultdict(list)
            signals=[]
            for k in range(max(d)+1):
                subset=[i for i,v in enumerate(d) if v==k]
                for i in subset:classes[k,n[i]].append(i)
                r=[ratios[i] for i in subset];v=[y[i] for i in subset]
                signals.append(dict(distance=k,size=len(subset),first_min=min(v),first_max=max(v),ratio_min=min(r),ratio_max=max(r)))
            win=max(classes.values(),key=lambda ids:max(y[i] for i in ids)/min(y[i] for i in ids))
            a,b=sorted(win,key=lambda i:y[i])[::len(win)-1 or 1] if len(win)>1 else (win[0],win[0])
            row.update(front=signals,split=dict(distance=d[a],paths=n[a],low=sites[a],high=sites[b],amp_low=y[a],amp_high=y[b],ratio=y[b]/y[a]))
            print(row['prompt'],row['split'],signals[-1])
        results.append(row)
    assert len(results)==8
    (home/'results.json').write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__':test()
