from analysis import *
from launch import jobs
from volume import large
from amplitude import extended
import hashlib
def run(early=False):
    for manifest in ('protocol.sha256','volume.sha256','amplitude.sha256'):
        for line in Path(manifest).read_text().splitlines():
            sha,f=line.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    names={}
    for phase in (1,2,3,4):names.update(jobs(phase))
    names.update(large());names.update(extended())
    available=[];missing=[]
    for name,c in names.items():
        if not Path(name+'.txt').exists():
            missing.append(name);continue
        assert json.loads(Path(name+'.json').read_text())==c
        available.append(name)
    runs=evaluate(available)
    for name,r in runs.items():
        if not name.startswith('p5'):continue
        _,a,_=moments(name);_,b,_=moments(name.replace('p5','p2'))
        r['vs500']={t:compare(a,b,t) for t in (400,1600,7232) if t in a and t in b}
    amplitude={}
    for name,r in runs.items():
        if name[:2] not in ('p3','p6') or r['config']['gamma']<=0:continue
        ref='p'+('1' if name[1]=='3' else '2')+name[2:]
        w=runs[ref]
        key=dict(first1600=max(r['leak1600'])/max(w['leak1600']) if 'leak1600' in r else None,
                 whole=max(r['max_leak'])/max(w['max_leak']) if r['last']==w['last'] else None,
                 above=max(r['max_leak'])>1e-6)
        if name.startswith('p6') and r['last']==7232:
            _,x,_=moments(name);_,y,_=moments(ref[:-1]+'0')
            key['free_difference']=compare(x,y,7232)
        amplitude[name]=key
    parity={}
    for name in available:
        if not name.startswith('p4'):continue
        ref=name.replace('p4','p1').replace('-','')
        if ref not in runs:continue
        _,a,_=moments(name);_,b,_=moments(ref)
        parity[name]=dict(core=max(abs(x['core']-b[t]['core']) for t,x in a.items()),
             peak=max(abs(x['peak']-b[t]['peak']) for t,x in a.items()),mean=max(abs(x['mu']+b[t]['mu']) for t,x in a.items()))
    brief(runs)
    if not early:Path('results.json').write_text(json.dumps(dict(trials=runs,not_run=missing,parity=parity,amplitude=amplitude),allow_nan=False,indent=1)+'\n')
    return runs,parity
if __name__=='__main__':run()
