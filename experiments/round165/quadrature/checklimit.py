from run import *
def check(d):
    free={x['index']:x for x in json.loads(Path('limit.json').read_text())}
    out=[]
    for r in d['rows']:
        c=r['index'];f0=free[c]
        z=dict(index=c,group=r['group'],long_ratio=f0['long_ratio'])
        for b,l in enumerate(laws):
            records=[list(map(float,t.split())) for t in Path(f'raw{2*c+b}.txt').read_text().splitlines()]
            h=.2/r['n'];T=r['period']/h
            def integrate(a):
                return fsum(max(0,min((a+1)*T,i+1)-max(a*T,i))*u[12] for i,u in enumerate(records[:-1]))/T
            z[l]=[err(f0['bond'][i],integrate(i)) for i in range(2)]
        out.append(z)
    for n in (2,4,8):
        sub=[x for x in out if free[x['index']]['n']==n]
        if sub:print(n,len(sub),span([x['long_ratio'] for x in sub]),*[max(max(x[l]) for x in sub) for l in laws])
    return out
if __name__=='__main__':
    partial='--partial' in sys.argv
    d=evaluate(True) if partial else json.loads(Path('results.json').read_text())
    z=check(d)
    if not partial:Path('limit-errors.json').write_text(json.dumps(z,allow_nan=False,indent=2)+'\n')
