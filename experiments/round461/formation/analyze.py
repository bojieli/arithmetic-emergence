import collections,glob,csv,statistics as s
groups=collections.defaultdict(dict)
results=[]
for f in sorted(glob.glob('data/*.txt')):
    seed,rev,pin,dx,dt,L=f[5:-4].split('_')
    d=[list(map(float,l.split())) for l in open(f)]
    assert len(d)==241 and d[-1][0]==2400
    c0=d[0][3]; final=s.mean(row[3] for row in d[160:]); yzero=next((t for t,y,*_ in d if y<=0),-1)
    err=max(abs(row[2]/d[0][2]-1) for row in d)
    res=dict(seed=seed,rev=rev,pin=pin,dx=dx,dt=dt,L=L,C0=c0,late=final,ratio=final/c0,E0=d[0][2],err=err,zero=yzero,ipr=s.mean(row[4] for row in d[160:]),double=next((row[0] for row in d if row[3]>2*c0),5000))
    results.append(res)
    groups[(L,dx,dt,rev,pin)][seed]=res
assert len(results)==240
with open('summary.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=list(results[0]));w.writeheader();w.writerows(results)
for (L,dx,dt,rev,pin),g in sorted(groups.items()):
    def med(k):return s.median(r[k] for r in g.values())
    freeze=groups[(L,dx,dt,rev,'2')]
    beats=sum(r['late']>freeze[i]['late'] for i,r in g.items())
    print(L,dx,dt,'rev'+rev,'pin'+pin,'peak %.3f→%.3f ratio %.3f ipr %.3f'%(med('C0'),med('late'),med('ratio'),med('ipr')),'doubles',sum(r['ratio']>2 for r in g.values()),'beats',beats,'max err %.3g'%max(r['err'] for r in g.values()),'zero',med('zero'),'early',sum(r['double']<r['zero'] for r in g.values()))
