from settings import *
from submit import check
from analysis import *
from settings import jobs
def run():
    check()
    validation={};trials={};pairs={};unrun=[];states={};deltas={}
    for group in (0,1):
        for label,c in jobs(group).items():
            if not Path(label+'.txt').exists():
                unrun.append(label);continue
            assert json.loads(Path(label+'.json').read_text())==c
            rows,stop=read(c,label)
            if stop!=None:
                trials[label]=dict(config=c,stop=stop)
                if not c['gamma']:validation[label]=dict(passed=False)
                continue
            states[label]=rows
            metrics0=metrics(c,rows,stop)
            trials[label]=metrics0
            k=round(c['carrier']*1000)
            g=round(c['gamma']*1000)
            if not g:
                name=f'../branch/d2k{k}p1'
                target=read(c,name,True)[0];val=compare(rows,target)
                fractions=json.loads(Path(name+'.ball').read_text())
                err=max(abs(rows[75]['paths'][r][v]-z[v]) for r,z in fractions.items() for v in ('intensity','charge','momentum','negative'))
                val.update(sphere_error=err,passed=err<1e-7 and val['action']<1e-8 and max(val['signal'].values())<1e-7)
                validation[label]=val
                print('check',label,val['passed'],max(val['signal'].values()),err)
            if not k or f'b0g{g}'not in states:continue
            pairs[label]={p:timing(c,states[f'b0g{g}'],rows,p)for p in paths}
            p=pairs[label]['projected']
            if g:
                ref=pairs[f'b{k}g0']['projected']
                deltas[label]=dict(ratio=p['samples'][-1]['ratio']-ref['samples'][-1]['ratio'],age=p['age']-ref['age'],floor=p['floor']-ref['floor'])
            print(label,p['passes'],p['floor'],p['samples'][-1]['ratio'],p['delay_summary']['ratio_pass'],deltas.get(label))
    Path('results.json').write_text(json.dumps(dict(validation=validation,trials=trials,deltas=deltas,pairs=pairs,unrun=unrun),allow_nan=False,indent=1)+'\n')
    assert all(test['passed']for test in validation.values())
if __name__=='__main__':run()
