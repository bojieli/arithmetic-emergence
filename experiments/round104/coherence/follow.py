from run import *
from masks import arrival
from symgpu import modes as variants
if __name__=='__main__':
    for line in Path('sym.sha256').read_text().splitlines():
        sha,f=line.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    results=[]
    for n in (400,500,600):
        base=records(n,0)
        for m in sorted(set(modes.get(n,[])+variants.get(n,[]))):
            data=base if m==0 else records(n,m)
            errs=[];pks=[];arrival_obs=[]
            for (j,a,b),(z,v,g) in data.items():
                if a<0:continue
                x=arrival(n,m,j,a);y=g[10+j]-data[j,-1,b][2][10+j]
                errs.append(abs(x-y));pks.append(abs(x));arrival_obs.append(abs(y))
            row=dict(n=n,m=m,err=max(errs),peak=max(pks),obs=max(arrival_obs))
            if m>=22 or n==600:
                for d in (0,1):
                    q=analyze(n,m,data,base,d)
                    row[q['method']]=q
                q=row['projection']
                print(n,m,*[q[k] for k in ('right','false','both','matched','sub')],f"{q['matched_max']:.3g}",f"{row['err']:.2g}",flush=True)
            results.append(row)
    print('First gradient error',max(r['err'] for r in results))
    Path('follow.json').write_text(json.dumps(results,separators=(',',':'),allow_nan=False)+'\n')
