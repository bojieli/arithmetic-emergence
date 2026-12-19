from run import *
from rplan import modes,config
def reference(n,c,i):
    d=array('d',Path(f'r{n}_{c}_24_{i}.bin').read_bytes())
    assert len(d)==672*288 and all(map(math.isfinite,d))
    return {key:d[j*672:j*672+672] for j,key in enumerate(product(range(8),range(-1,5),range(-1,5)))}
def restore(d):
    tA=next((j for j in range(8,34) if d[6*j+5]>.01),None)
    tB=next((j for j in range(8,34) if d[6*j+4]>.0005),None)
    gate=max(tA+1,tB+2) if tA!=None and tB!=None else 34
    c=tuple(d[3:48:6])
    seq=[complex(d[i],d[i+1]) for i in range(0,204,6)]
    g=d[2:204:6]
    results={'raw':(seq,g,0),'gate':(seq,g,gate)}
    for a,name in enumerate(('full','middle','small')):
        fg=list(g);s=list(seq)
        for k in range(2):
            r=204+78*a+k*234
            m=d[r:r+78:3]
            z=[complex(d[j+1],d[j+2]) for j in range(r,r+78,3)]
            if tB!=None:
                s=[x-y for x,y in zip(s,series(c,tB+k,z,False))]
            if tA!=None:
                fg=[x-y for x,y in zip(fg,series(c,tA+k,m,True))]
        if not a:
            # Timing gate removed, but wait for necessary measurements.
            results['open']=(s,fg,max(tA+1 if tA!=None else 8,tB+2 if tB!=None else 8))
        results[name]=(s,fg,gate)
    return tA,tB,results
def analyze2(n,c,i,base):
    data=reference(n,c,i)
    match=(n,c,24) in trials and i in trials[n,c,24]
    if match:
        prior=records(n,c,24,i)
        assert all(d[:204]==prior[k][:204] for k,d in data.items())
    methods={};obs=[]
    for key,d in data.items():
        j,a,b=key
        tA,tB,results=restore(d)
        obs.append((tA,tB,a,b,j))
        for m,(s,g,gate) in results.items():
            t,k=decision(s,gate);live=min(a,b)>=0
            row=dict(j=j,a=a,b=b,tA=tA,tB=tB,t=t,k=k,live=live,right=live and k==a*b%5 and t>=j+10,
                     error=error(g,t,c),matched=error(g,base[key],c),peak=max(map(abs,s)))
            methods.setdefault(m,[]).append(row)
    return dict(n=n,c=c,i=i,setting=modes[i],matched_raw=match,
        Aoff=sum(x!=(j+10 if a>=0 else None) for x,y,a,b,j in obs),
        Boff=sum(y!=(j+8+(i==11) if b>=0 else None) for x,y,a,b,j in obs),
        scores={k:summarize(v) for k,v in methods.items()},rows=methods['full'])
def compute2(n,c,ids):
    base={k:decision(restore(v)[2]['raw'][0])[0] for k,v in reference(n,c,0).items()}
    out=[]
    for i in ids:
        r=analyze2(n,c,i,base);out.append(r)
        s=r['scores']
        def display(name):return '/'.join(str(s[name][k]) for k in ('right','false','both','matched'))
        print(n,c,i,r['Aoff'],r['Boff'],*(display(k) for k in ('raw','open','full','middle','small')),flush=True)
    return out
if __name__=='__main__':
    for line in Path('refine.sha256').read_text().splitlines():
        sha,f=line.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    out=[]
    for (n,c),ids in config.items():out+=compute2(n,c,ids)
    Path('refined.json').write_text(json.dumps(out,separators=(',',':'),allow_nan=False)+'\n')
