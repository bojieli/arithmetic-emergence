from metrics import *
from cgpu import controls
import hashlib
def archive_match(name,idx):
    ref=Path(f'../../round96/core/reference{idx}.txt')
    target={int(z[1]):z[3:6]+z[16:26] for z in [list(map(float,s.split())) for s in ref.read_text().splitlines()]}
    cfg,values=read(name)
    gaps=[max(abs(x-y) for x,y in zip(r[2:15],target[int(r[1])])) for r in values if r[1]%8==0]
    return dict(samples=len(gaps),max_absolute=max(gaps),exact=sum(d==0 for d in gaps))
def result(short=False):
    for manifest in ('protocol.sha256','control.sha256'):
        for line in Path(manifest).read_text().splitlines():
            sha,f=line.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    primary=['positive','negative','baseline','larger_positive','larger_negative','larger_zero','tiny','reduced']
    if not short:primary+=['weak_zero','weak_positive','weak_negative','long_zero','weak_long_zero']
    reports={};curves={}
    for name in primary:
        a,r=analysis(name)
        r['snapshots']={j:x for j,x in a.items() if j in (0,1,8,16,32,40,41,45,48,52,53,128,1600,1808,3616,5424,7232)}
        r['impulse']=impulse(a,r['configuration'])
        curves[name]=a
        reports[name]=r
    matches=dict(baseline=archive_match('baseline',0))
    if not short:
        matches.update(long_zero=archive_match('long_zero',0),weak_long_zero=archive_match('weak_long_zero',1))
    tests=[]
    for d in (1,2,4,8):
        for name,c in controls(d).items():
            if short and not Path(name+'.txt').exists():continue
            a,r=analysis(name)
            assert r['configuration']==c
            tests.append(dict(name=name,variant=c['variant'],gamma=c['gamma'],dt=.2/d,
                status=r['survived'],end=r['last']['t'],threshold=r['crosses'],rayleigh=r['first_negative'],half=r['half'],
                final_peak=r['last']['peak'],final_mean=r['last']['mean'],peak=r['peak'],largest_local=r['largest_local'],
                snapshots={j/d:a[j] for j in range(10*d,51*d,10*d) if j in a}))
    weak={}
    if not short:
        for k in ('weak_positive','weak_negative'):
            w=compare(curves[k],curves['weak_long_zero'],128)
            weak[k]=dict(maximum=w,close=w['core']<.01 and w['amp']<.01 and w['x']<.1)
    return dict(primary=reports,overlaps=matches,weak=weak,tests=tests)
if __name__=='__main__':
    x=result()
    print(x['weak'],x['overlaps'])
    for k,r in x['primary'].items():
        print(k,r['last']['t'],r['last']['core'],r['last']['amp'],r.get('tail',{}).get('velocity'))
    Path('results.json').write_text(json.dumps(x,indent=1,allow_nan=False)+'\n')
