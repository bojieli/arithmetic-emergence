import json,math,hashlib
from pathlib import Path
def check():
    for m in ('protocol.sha256','mainbox.sha256'):
        for line in Path(m).read_text().splitlines():
            sha,name=line.split();assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==sha
def parse(name):
    path=Path(name+'.txt')
    return {int(y[1]):list(map(float,y[1:])) for y in [x.split() for x in path.read_text().splitlines() if x.startswith('D ')]}
def analyze(m,g):
    name=f'low{m}_{g}';raw=parse(name)
    N=m*m/(2*math.pi*.2*27.63408)
    curve={};shared=None
    for j,v in raw.items():
        assert len(v)==38
        z=[x/v[8] for x in v[28:36]]
        assert abs(sum(z[4:])-1.)<1e-12
        curve[j]=dict(tick=j,fraction=j/N,m1=z[:2],m2=z[2:4],quadrants=z[4:],
              core=v[3]/raw[0][10],radial=math.sqrt(v[9]/v[8]),peak=v[36])
    assert max(curve)==(7232 if m==500 else 8*round(2*N/8))
    if m!=400:
        old=parse('../'+('p1' if m==320 else 'p2')+'lowW'+str(g))
        shared=max(abs(x-y)/max(1,abs(x)) for j,v in old.items() for x,y in zip(v,raw[j][:28]+raw[j][36:]))
    chosen={tag:curve[j] for tag,z in [('split',.5),('shift',1),('return',2)] if (j:=8*round(N*z/8)) in curve}
    lo=min((r for r in curve.values() if .75<=r['fraction']<=1.25),key=lambda r:sum(r['m1']))
    out=dict(N=N,shared=shared,chosen=chosen,trough=lo,last=curve[max(curve)])
    if m==500:
        out['above90']=out['last']['quadrants'][-1]>.90
    else:
        split,shift,back=[chosen[k] for k in ('split','shift','return')]
        out['tests']=dict(split=max(abs(x-.25) for x in split['quadrants'])<.1,shift=max(shift['m1'])<-.35 and shift['quadrants'][-1]>.5,
             back=min(back['m1'])>0 and back['quadrants'][0]>back['quadrants'][-1])
    return out,curve
def result():
    check();runs={};curves={};comparisons={}
    for m in [320,400,500]:
        for g in ([1,0] if m<500 else [1]):
            k=f'{m}_{g}'
            r,a=analyze(m,g);runs[k]=r;curves[k]=a
        if m==500:continue
        a=runs[f'{m}_1']['chosen'];b=runs[f'{m}_0']['chosen']
        err=max(abs(y-z) for t in a for y,z in zip(a[t]['quadrants'],b[t]['quadrants']))
        comparisons[m]=dict(delta=err,passes=err<.01)
    scale={}
    for g in [1,0]:
        ratio=runs[f'400_{g}']['trough']['tick']/runs[f'320_{g}']['trough']['tick']
        rel=ratio/(400/320)**2-1
        scale[g]=dict(ratio=ratio,relative=rel,passes=abs(rel)<.1)
    return dict(trials=runs,comparison=comparisons,scaling=scale),curves
if __name__=='__main__':
    x,curves=result()
    for k,r in x['trials'].items():print(k,r.get('tests'),r['shared'],r['last']['quadrants'],r['trough']['tick'])
    print(x['comparison'],x['scaling'])
    Path('results.json').write_text(json.dumps(x,indent=1)+'\n')
