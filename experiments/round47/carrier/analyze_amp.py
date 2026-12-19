"""Compare absolute tag weight inside and outside the radius-five core, using overlapping histories for validation."""
import math,json,hashlib
from pathlib import Path
out=[];checks={}
def read(file):
    data={}
    checks[file.name]=hashlib.sha256(file.read_bytes()).hexdigest()
    for row in file.read_text().splitlines():
        m,n,v,t,*y=map(float,row.split())
        key=(m,n,v)
        r=data.setdefault(key,[])
        assert t==len(r) and all(map(math.isfinite,y))
        r.append(y)
    return data
baseline=read(Path('baseline.txt'))
for eps in (1,3,10,30):
    file=Path(f'amp{eps}.txt')
    assert file.exists()
    data=read(file)
    for (m,n,v),r in data.items():
        assert len(r)==721
        if eps==10 and m==80:
            assert max(abs(x-y) for a,b in zip(r,baseline[m,n,v]) for x,y in zip(a,b))<1e-9
        core=[a[3]*a[8] for a in r]
        halo=[a[8]-c for a,c in zip(r,core)]
        row=dict(m=m,n=n,v=v,eps=eps/1000,initial_norm=r[0][8],min_core=min(a[3] for a in r),
            first_below_half=next((t for t,a in enumerate(r) if a[3]<.5),None),snapshots={})
        for t in range(120,721,120):
            sl=slice(t-59,t+1)
            row['snapshots'][t]=dict(mean_core=sum(core[sl])/(60*r[0][8]),mean_halo=sum(halo[sl])/(60*r[0][8]),
                mean_fraction=sum(a[3] for a in r[sl])/60,min_tag_amplitude=min(a[7] for a in r[sl]),
                mean_tag_amplitude=sum(a[7] for a in r[sl])/60)
        out.append(row)
        print(m,n,v,eps,row['first_below_half'],*[tuple(round(z[k],3) for k in ('mean_core','mean_halo','mean_fraction','mean_tag_amplitude')) for t,z in row['snapshots'].items() if t in (240,480,720)])
Path('amplitude.json').write_text(json.dumps(dict(sha256=checks,runs=out),indent=2)+'\n')
