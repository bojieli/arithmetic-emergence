def load_channel(row,h):
    U,D,samples=row['U'],row['D'],row['samples']
    radial=row['r']
    def decode(values,first):
        return {first+j:complex(z[0],z[1])for j,z in enumerate(values)}
    pilot=(decode(U,-radial),decode(D,-radial),None)
    d={294:pilot}
    for key,values in samples.items():
        j=int(key)
        xi,u,v=values
        if j!=294:d[j]=decode(u,xi),decode(v,xi),None
    return d
def fractions(weights,h,t,z):
    n=(1 if z>=0 else -1)*floor(abs(z)/h+.5)
    idx,a,b=weights[str(t)]
    assert n==idx
    return a,b
def select(rows,h):
    power=[]
    for ch in rows:
        U=ch[294][0]
        power.append(sum(q*q for i in range(-round(3/h),round(3/h)+1) for q in (U[i].real,U[i].imag)))
    s=max(range(5),key=power.__getitem__)
    return s,[sqrt(y/power[s])for y in power]
def verify(raw):
    refs={};out={}
    h=raw['h']
    for n,rows in raw['records'].items():
        for pose,channels in rows.items():
            data=[load_channel(q,h)for q in channels]
            s,power=select(data,h)
            if n=='stationary':
                for i,d in enumerate(data):refs[pose,i]=reference(d,h,channels[i]['weights'])
                continue
            center,rs=refs['origin',0]
            result=out.setdefault(n,{})[pose]=dict(selected=s,pilot=power,tests={})
            for key,i in [('bank',s),('site',7),('XY',0),('YX',6),('raw',5)]:
                d=data[i];cals={'center':(center,rs),'matched':refs[pose,i]}
                if key=='bank':cals.update({k:(z,rs)for k,z in raw['external'].items()})
                result['tests'][key]={k:test_channel(h,d,ref,rq,channels[i]['weights'],power[i])for k,(ref,rq) in cals.items()}
    for n,rows in out.items():
        print(n,'correct residue',sum(r['selected']==raw['targets'][p] for p,r in rows.items()),'/',len(rows))
        for k in ('bank','site','XY','YX','raw'):
            print(k,'center passes',sum(bool(r['tests'][k]['center'].get('usable'))for r in rows.values()),'matched passes',sum(bool(r['tests'][k]['matched'].get('usable'))for r in rows.values()))
        for p in ('origin','y','far'):
            r=rows[p]
            print(p,'XY relative signal',r['pilot'][0],'blind (ratio, checks)',{k:(a.get('ratio'),a.get('accepted'))for k,a in r['tests']['bank'].items()})
    return out
if __name__=='__main__':
    for line in Path('archive.sha256').read_text().splitlines():
        h,p=line.split()
        assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
    raw=json.loads(gzip.decompress(Path('samples.gz').read_bytes()))
    Path('results.json').write_text(json.dumps(verify(raw),allow_nan=False,indent=1)+'\n')
