from pathlib import Path
import tempfile,json,math,subprocess,statistics,hashlib
root=Path(__file__).resolve().parent
assert hashlib.sha256((root/'protocol.md').read_bytes()).hexdigest()=='441d3ff8275cf816a092ed85dcf60030c5d1eac610e19408f654a75b8ba8a0f8'
base=root.parents[1]
spec=json.loads((base/'round70/normal/results.json').read_text())['eigenvalues']
archive={}
for l in (base/'round66/joint/samples.txt').open():
    v,u,n,m,t,a,b,orig,c,*_=map(float,l.split())
    if a==b==0 and m==5:archive[v,int(t)+2]=c
def simulate(tag,v,phase=0,cut='1e-100',F=1,L=300,screen=0,extra=59):
    args=[v,phase,cut,F,L,screen,extra]
    lines=subprocess.check_output([exe,*map(str,args)],input=' '.join(map(str,spec)),text=True).splitlines()
    center=[];fraction=[];floor_count=[];raw={}
    for l in lines:
        s,*p=l.split()
        if s=='C':
            t,c,r,e,f=map(float,p)
            assert t==len(center)
            center.append(c);fraction.append(r);floor_count.append(f)
        else:
            k,j,t=map(int,p[:3]);norm,total,core,leak=map(float,p[3:])
            r=raw.setdefault(k,[[] for _ in range(4)])
            assert j==len(r[t])
            r[t].append([norm,total,core,leak])
    d=dict(tag=tag,params=args,carrier=[],modes={})
    if phase==0 and F==1 and cut=='1e-100' and L==300:
        d['archive_error']=max(abs(center[t]-archive[v,t]) for t in range(3,603))
    for j,n in enumerate([300,600,1200,2400]):
        speed=statistics.linear_regression(range(n+1),center[:n+1]).slope*5
        d['carrier'].append(dict(t=n/5,speed=speed,center=center[n],drift=center[n]-center[0]-v*n/5,
            min_fraction=min(fraction[:n+1]),max_floor_fraction=max(floor_count[:n+1])/(5*L*F)))
    for k,r in raw.items():
        d['modes'][k]=[]
        for t,a in enumerate(r):
            assert len(a)==12
            def gains(i):
                g=[z[i]/z[0] for z in a]
                return dict(aligned=g[:2],gaussian=g[2:],lower=max(g),upper=max(z[i] for z in a[2:])/.2)
            d['modes'][k].append(dict(total=gains(1),core=gains(2),floor_leak=a[2][3] if k==71 else None))
    d['leaders']=[max((r[t]['core']['lower'],k) for k,r in d['modes'].items() if k>0) for t in range(4)]
    print(tag,d.get('archive_error'),d['leaders'],d['carrier'][-1],flush=True)
    return d
with tempfile.TemporaryDirectory() as path:
    exe=Path(path)/'study'
    subprocess.run(['c++','-std=c++17','-O3',root/'study.cpp','-o',exe],check=True)
    rows=[simulate('v'+str(v),v,screen=2) for v in (.25,0,.35,.45)]
    peak=rows[0]['leaders'][-1][1]
    rows+= [simulate('phase',.25,phase=1.5,extra=peak),simulate('long',.25,L=600,extra=peak),
            simulate('F2',.25,F=2,extra=peak),simulate('cut40',.25,cut='1e-40',extra=peak),simulate('cut200',.25,cut='1e-200',extra=peak)]
    out=dict(runs=rows,union_bound=len(rows)*150*8*math.erf(.2/math.sqrt(2))**10)
    (root/'results.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
