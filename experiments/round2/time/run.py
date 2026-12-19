from bisect import bisect_left
from statistics import mean,stdev
from math import sqrt
from random import Random
from pathlib import Path
import json
R=Random(901274)
windows=[(0,.25,1),(0,.5,.5),(.75,1,1),(0,.25,.25)]
def f(x):return (x+x*x)/2
def observables(vs):
    best=[]
    for y in vs:
        i=bisect_left(best,y)
        if i==len(best):best.append(y)
        else:best[i]=y
    return len(best),len(vs)
def summarize(v):
    return dict(avg=mean(v),se=stdev(v)/sqrt(len(v)),rmse=sqrt(mean((x-1)**2 for x in v)))
def test(n,K):
    rows=[[] for _ in windows]
    for _ in range(K):
        pts=sorted((R.random(),R.random()) for j in range(n))
        m=observables([y for x,y in pts])[0]
        assert all(f(x)<f(t) for (x,y),(t,z) in zip(pts,pts[1:]))
        for row,(a,b,c) in zip(rows,windows):
            v=[y for x,y in pts if a<x<b and y<c]
            l,count=observables(v)
            assert v==[y for x,y in pts if f(a)<f(x)<f(b) and y<c]
            row.append((l/m,sqrt(count/n)))
    out=[]
    for (a,b,c),r in zip(windows,rows):
        d=dict(box=[a,b,c])
        for name,t in [('uniform',sqrt((b-a)*c)),('warped',sqrt((f(b)-f(a))*c))]:
            d[name]=dict(target=t,chain=summarize([x/t for x,y in r]),count=summarize([y/t for x,y in r]))
        out.append(d)
    return dict(n=n,trials=K,windows=out)
for n in range(1,31):
    v=[R.random() for _ in range(n)]
    lengths=[]
    for i,x in enumerate(v):
        lengths.append(1+max((lengths[j] for j in range(i) if v[j]<x),default=0))
    assert max(lengths)==observables(v)[0]
data=[test(n,128) for n in (256,1024,4096,16384)]
for x in data:
    print(x['n'],[(round(z['uniform']['chain']['rmse'],4),round(z['uniform']['count']['rmse'],4),round(z['warped']['chain']['rmse'],4)) for z in x['windows']])
Path('results.json').write_text(json.dumps(data,indent=2)+'\n')
