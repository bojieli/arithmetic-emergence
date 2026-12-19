import collections,statistics as s,csv,glob
groups=collections.defaultdict(dict)
rows=[]
for f in sorted(glob.glob('cold/*.txt')):
    seed,rev,pin,dx,dt,L,period=f[5:-4].split('_')
    d=[list(map(float,l.split())) for l in open(f)]
    assert len(d)==241
    row=dict(seed=seed,rev=rev,pin=pin,dx=dx,L=L,period=period,dt=dt,C0=d[0][3],late=s.mean(r[3] for r in d[160:]),first=next((r[0] for r in d if r[3]>2*d[0][3]),5000),zero=next((r[0] for r in d if r[1]<0),5000),err=max(abs(r[2]/d[0][2]-1) for r in d),peak=max(r[3] for r in d))
    rows.append(row);groups[(L,dx,period,rev,pin)][seed]=row
assert len(rows)==240
with open('cold.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
for (L,dx,period,rev,pin),g in sorted(groups.items()):
    def med(k):return s.median(r[k] for r in g.values())
    freeze=groups[(L,dx,period,rev,'2')]
    print(L,dx,period,'rev'+rev,'pin'+pin,'C0 %.3f late %.3f peak %.3f first %d zero %d max err %.2g'%(med('C0'),med('late'),med('peak'),med('first'),med('zero'),max(r['err'] for r in g.values())),'doubles',sum(r['late']>2*r['C0'] for r in g.values()),'beats',sum(r['late']>freeze[i]['late'] for i,r in g.items()))
for rev in '01':
    for pin in '012':
        a=groups[('512','2','256',rev,pin)]
        b=groups[('256','2','256',rev,pin)]
        print('replication',rev,pin,max(abs(a[i]['late']-b[i]['late']) for i in a))
