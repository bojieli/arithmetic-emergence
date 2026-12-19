from variation_score import *
def mono(r,q):
    d=design(r,q)
    eigen=d['base']+lam(q)
    u,p=1.,complex(*d['previous'])
    A=p.imag/.2
    H=[]
    for e,F in zip(lapse.G,U):
        H.append(e*eigen*abs(u)**2)
        p,u=u,(2+.04*(fp(F)-eigen))*u-p
    periodic=abs(u-cmath.exp(-.8j*d['frequency']))
    assert periodic<1.e-11
    susceptibility=-.001*mean(H)/A
    transfer=lapse.slope(eigen)
    return dict(r=r,q=q,omega=d['frequency'],eigen=eigen,source=susceptibility,transfer=transfer,relative=abs(transfer/susceptibility-1),ratio=-susceptibility/(.001*d['frequency']))
def test(c):
    i=c['index']
    v=analyze(c)
    raw=[list(map(float,line.split())) for line in Path(f'raw{300+i}.txt').read_text().splitlines()][:-1]
    out=[]
    for r in (1,2):
        j=2+40*(r-1)
        H=sum(lapse.G[n%4]*t[j+7] for n,t in enumerate(raw))
        A=raw[0][j]
        m=mono(r,c['q'] if r==1 else c['q2'])
        wave=H/(len(raw)*A*m['omega'])
        field=v['components'][r-1]['checks']['phase_fraction']
        out.append(dict(r=r,mono=m,wave=wave,field=field,density=H,spread=wave/m['ratio']-1,profile=field/wave-1))
    return dict(case=c,components=out)
def nonlinear(data):
    i=data['case']['index']
    b=[float(line.split()[2]) for line in Path(f'raw{400+i*2}.txt').read_text().splitlines()][:-1]
    assert len(b)==data['case']['steps']
    return 2*sum(lapse.G[n%4]*v for n,v in enumerate(b))/sum(x['density'] for x in data['components'])-1
if __name__=='__main__':
    partial='--partial' in sys.argv
    large=[mono(r,q) for q in [.25,.55] for r in (1,2)]
    rows=[]
    for c in settings():
        try:
            a=test(c)
            rows.append(a)
            a['nonlinear']=nonlinear(a)
        except FileNotFoundError:
            if not partial:raise
    d=[z for row in rows[:12] for z in row['components']]
    out=dict(rows=rows,large=large,transfer=max(t['relative'] for t in large+[z['mono'] for z in d]))
    out['mono']=span([x['mono']['ratio'] for x in d])
    for k in ('wave','field','spread','profile'):
        out[k]=span([x[k] for x in d])
    out['nonlinear_max']=max(abs(y['nonlinear']) for y in rows if 'nonlinear' in y)
    if not partial:
        assert len(rows)==18
        Path('spectral.json').write_text(json.dumps(out,allow_nan=False,indent=2)+'\n')
    print({k:v for k,v in out.items() if k not in ('rows','large')})
    print('large',[(m['q'],m['r'],m['ratio']) for m in large])
