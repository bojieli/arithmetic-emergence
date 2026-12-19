import json,math
from pathlib import Path
from tangent import configs
def analyze():
    A={}
    for line in Path('tangent.txt').read_text().splitlines():
        row=tuple(map(float,line.split()))
        assert all(map(math.isfinite,row)) and len(row)==17
        assert abs(sum(row[5:16])/row[16]-1)<1e-12
        A.setdefault(row[:4],[]).append(row)
    assert set(A)==set(configs())
    nonlinear={tuple(r[i] for i in (5,6,8,7,9,11)):r[16] for f in ('samples.txt','extra.txt') for line in Path(f).read_text().splitlines() if (r:=list(map(float,line.split())))[0]==20 and r[10]==0}
    out=[]
    for key,rows in A.items():
        v,eps,k,d=key
        assert [r[4] for r in rows]==list(range(0,601,20))
        def allowed(l):
            mod=4 if eps else 20
            return (l-k)%mod==0 or (l+k)%mod==0
        last=rows[-1]
        bad=max(sum(r[5+l] for l in range(11) if not allowed(l))/r[16] for r in rows)
        gain=last[-1]/rows[0][-1]
        entry=dict(v=v,eps=eps,k=k,d=d,peak_fraction_forbidden=bad,
            gain600=gain,dominant600=max(range(11),key=lambda l:last[5+l]),fraction600=[x/last[-1] for x in last[5:16]],
            tangent480=rows[24][-1])
        if k==3:
            entry['nonlinear_over_tangent480']={str(a):nonlinear[(*key,a,480)]/(rows[24][-1]*a*a) for a in (1e-6,1e-10) if (*key,a,480) in nonlinear}
        print(v,eps,int(k),int(d), '%.3g %.3g %d %.4g'%(bad,gain,entry['dominant600'],max(entry['fraction600'])),entry.get('nonlinear_over_tangent480',''))
        out.append(entry)
    Path('tangent_results.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
if __name__=='__main__': analyze()
