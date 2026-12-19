from analysis import *
from gpu import check
from pathlib import Path
import json,sys
def real_error(name,c):
    numbers=lambda p:[list(map(float,row.split()[int(p=='txt'):])) for row in Path(name+'.'+p).read_text().splitlines()]
    gpu,real=numbers('txt'),numbers('real')
    assert len(gpu)==len(real) and gpu[-1][0]==c['steps']
    idx=[0,1,2,3,5,6,23,24]
    if not c['carrier']:idx.extend([25,26])
    dif=[max(abs(a[i]-b[j])/(1+abs(b[j])) for a,b in zip(gpu,real)) for j,i in enumerate(idx)]
    return dict(indices=idx,relative_or_absolute=dif,passed=max(dif)<1.e-8)
def ref_check():
    ref=json.loads(Path('R149.json').read_text());tim=json.loads(Path('spectral_timing.json').read_text())
    checks={}
    for mode,key in [('center','projected'),('predicted','drift')]:
        for row in ref[mode]:
            name=f"h11k{round(1000*row['k'])}g0"
            f=json.loads(Path(name+'.ball').read_text())[key]
            diff=None
            if row['k']:
                diff=tim[name][key]['samples'][-1]['ratio']-row['ratio']
            half={q:row[q][0]<=f[q]<=row[q][1] for q in ('intensity','charge')}
            checks[key+'_'+name]=dict(inside=half,error=diff)
            assert all(half.values()) and (diff==None or abs(diff)<1.e-7)
    return checks
def validate(name,c,v):
    ref,stop=read(c,name,True)
    obs=compare(v,ref);obs['passed']=len(v)==len(ref) and max(obs['signal'].values())<1e-7 and obs['action']<1e-8
    if Path(name+'.ball').exists():
        target=json.loads(Path(name+'.ball').read_text())
        obs['sphere_error']=max(abs(v[75]['paths'][k][q]-r[q]) for k,r in target.items() for q in ('intensity','charge','momentum','negative')) if len(v)>75 else None
        obs['passed']&=obs['sphere_error']!=None and obs['sphere_error']<1e-7
    return obs
def execute(only=None):
    check()
    cases={};unrun=[];spectral={};counter={};pairs={};trials={};deltas={}
    for j in only or [7,8,0,1,9,2,3,4,5]:
        for name,c in jobs(j).items():
            if not Path(name+'.txt').exists():
                unrun.append(name);continue
            assert json.loads(Path(name+'.json').read_text())==c
            v,stop=read(c,name)
            if not v:
                cases[name]=dict(config=c,stop=stop)
                continue
            if not c['gamma']:spectral[name]=validate(name,c,v)
            if Path(name+'.real').exists():counter[name]=real_error(name,c)
            if len(v)<2:
                cases[name]=dict(config=c,stop=stop)
                continue
            cases[name]=metrics(c,v,stop)
            if c['T']<30:continue
            trials[name]=v
            if c['gamma']:
                ref=name.split('g')[0]+'g0'
                if ref in trials:deltas[name]=compare(v,trials[ref])
            if not c['carrier']:continue
            rest=f"h{j}k0g{round(1000*c['gamma'])}"
            if len(trials.get(rest,[]))<81 or len(v)<76:continue
            data={}
            for k in paths:
                y=timing(c,trials[rest],v,k);data[k]=y
                if k=='axis':continue
                pair_t=[x['t'] for x,z in zip(v,trials[rest]) if min(o['paths'][k][w] for o in (x,z) for w in ('intensity','charge'))>.5]
                y['together']=[min(pair_t),max(pair_t),len(pair_t)] if pair_t else []
            pairs[name]=data
            if name in deltas and ref in pairs:
                deltas[name]['age']={k:data[k]['age']-pairs[ref][k]['age'] for k in paths if 'age' in data[k] and 'age' in pairs[ref][k]}
    return dict(validation=spectral,real=counter,R149=ref_check(),trials=cases,pairs=pairs,changes=deltas,unrun=unrun)
if __name__=='__main__':
    r=execute(list(map(int,sys.argv[1:])))
    Path('results.json').write_text(json.dumps(r,allow_nan=False,indent=1)+'\n')
    for key in ('validation','real'):
        for k,y in r[key].items():print(key,k,y['passed'],max(y.get('signal',{}).values(),default=None),y.get('sphere_error'),max(y.get('relative_or_absolute',[]),default=None))
    for name,z in r['pairs'].items():
        for key in ('charge','drift','projected'):
            y=z[key]
            print(name,key,y.get('passes'),y.get('floor'),y.get('samples',[{}])[-1].get('ratio'),y.get('together'),y.get('delay_summary',{}).get('ratio_pass'))
    if not all(y['passed'] for k in ('validation','real') for y in r[k].values()):raise SystemExit(1)
