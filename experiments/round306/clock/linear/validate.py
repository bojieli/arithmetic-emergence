import runpy
model=runpy.run_path('run.py')
globals().update({k:v for k,v in model.items()if not k.startswith('_')})
import hashlib
def unpack(x):
    a=x['clock']
    return dict(ratio=a.get('ratio'),v=a['estimate'].get('v'),timing=a.get('timing',False),
                count=a.get('accepted'),error=a.get('error'))
def load(p):return json.loads(p.read_text())
def assess(d,L,td):
    label=f'd{d}L{L}'
    record=load(base/(label+'.json'))['records']
    free=load(path/('lattice'+label+'.json'))
    continuum={k:load(path/f'continuumd{k}L{L}.json')for k in (d,16,32)}
    out={}
    known=(path/'observed.txt').read_text().splitlines()
    group=groupings()[d,L]
    for n,c in group.items():
        z=out[n]=dict(known='../'+n+'.bin'in known)
        f=lattice(td,dict(c,gamma=0.))
        if (base/(n+'.bin')).exists():
            active=isolate(c['h'],decode_file(base/(n+'.bin'),c['h'])[0],0,not c['velocity'])
            z['pilot']=[max(abs(b-active[294][i][j])for j,b in f[294][i].items())/max(map(abs,f[294][i].values()))for i in (0,1)]
        if not c['velocity']:continue
        z['free']=unpack(free[n])
        for k,r in continuum.items():z[f'c{k}']=unpack(r[n.replace(label,f'd{k}L{L}')])
        if n not in record:continue
        actual=record[n]['origin']['scores']['blind']['center']
        z['active']=dict(v=actual.get('v'),timing=actual.get('timing',False),
              count=actual.get('accepted'),ratio=actual.get('ratio'),error=actual.get('error'))
        if z['free']['ratio']!=None and z['active']['ratio']!=None:
            z['delta']=z['active']['ratio']-z['free']['ratio']
            z['steps']=z['active']['count']-z['free']['count']
            z['passed']=abs(z['delta'])<1.e-4 and abs(z['steps'])<=1
            z['mesh']=z['free']['ratio']-z[f'c{d}']['ratio']
            z['sensor']=z[f'c{d}']['ratio']-z['c32']['ratio']
        else:z['passed']=False
    return out
if __name__=='__main__':
    for line in (path/'forecast.sha256').read_text().splitlines():
        h,p=line.split()
        assert hashlib.sha256((path/p).read_bytes()).hexdigest()==h,p
    with tempfile.TemporaryDirectory()as temp:
        td=Path(temp)
        subprocess.run(['c++','-O3','-std=c++17',blind.parent/'local/local.cpp','-o',td/'local'],check=True)
        for d,L in groupings():
            label=f'd{d}L{L}'
            if L==50 or not(base/(label+'.json')).exists()or len(sys.argv)>1 and label not in sys.argv:continue
            report=assess(d,L,td)
            (path/(label+'-control.json')).write_text(json.dumps(report,allow_nan=False,indent=1)+'\n')
            for mode in ('boost','shift'):
                entries=[z for n,z in report.items()if mode in n and 'active'in z]
                new=[z for z in entries if not z['known']]
                print(label,mode,'forecast',sum(z['passed']for z in new),'/',len(new),'max deviations',
                      [max((abs(z[q])for z in entries if q in z),default=None)for q in ('delta','steps','mesh','sensor')])
