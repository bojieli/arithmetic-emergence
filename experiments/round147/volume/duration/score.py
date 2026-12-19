from settings import *
from analysis import read,compare
from cmath import phase
from math import remainder
from submit import check
def observation(a):
    signal=[p['paths']['axis']['signal']for p in a]
    step=[remainder(phase(x)-phase(y),tau)for x,y in zip(signal,signal[1:])]
    return dict(minimum=min(step),minimum_time=.1*step.index(min(step)),negative=sum(x<=0 for x in step),
                focus_min=min(step[294:393]),focus_max=max(step[294:393]),focus_negative=sum(x<=0 for x in step[294:393]),
                amplitude_floor=min(map(abs,signal[294:394])),amplitude_max=max(map(abs,signal[294:394])))
def score():
    check()
    free={};direct={};validation={};differences={}
    for j in (0,1):
        reference=json.loads(Path('match.json'if j else 'test.json').read_text())
        for key,case in reference.items():
            a,_=read(case['config'],key,True)
            free[key]=observation(a)
        for label,c in jobs(j).items():
            if not Path(label+'.txt').exists():continue
            a,stop=read(c,label)
            if stop!=None:
                direct[label]=dict(failed=stop)
                if not c['gamma']:validation[label]=False
                continue
            path=[r['paths']['nominal']for r in a]
            fractions=[min(z['intensity'],z['charge'])for z in path]
            samples={i/10:path[i] for i in (294,303,343,384,393,400,450)}
            for p in samples.values():p.pop('signal')
            pass_times=[j*.1 for j,v in enumerate(fractions) if v>.5]
            direct[label]=dict(observation=observation(a),charge_drift=max(abs(v['Q']/a[0]['Q']-1)for v in a),
                negative=max(v['negative']for v in a),peak=max(v['peak']for v in a),mu=max(v['mu_peak']for v in a),
                floor=min(fractions[294:394]),success=sum(v>.5 for v in fractions[294:394]),times=samples,
                earliest=min(pass_times,default=None),latest=max(pass_times,default=None))
            if not c['gamma']:
                key='md2L90'if j else 'd2L90'
                ref,_=read(c,key,True)
                a,_=read(c,label)
                error=compare(a,ref)
                delta=max(abs(samples[float(t)][q]-v[q])for t,v in reference[key]['times'].items()for q in v)
                direct[label].update(versus_free=error,sphere_error=delta)
                validation[label]=delta<1e-7 and max(error['signal'].values())<1e-7 and error['action']<1e-8
            else:
                refname=f'r{j}g0';b,_=read(c,refname);a,_=read(c,label)
                differences[label]=compare(a,b)
                differences[label]['max_enclosure_change']=max(abs(x['paths']['nominal'][key]-y['paths']['nominal'][key])for x,y in zip(a,b)for key in ('intensity','charge'))
            print(label,validation.get(label),direct[label]['floor'],direct[label]['success'],direct[label]['earliest'],direct[label]['latest'])
    Path('results.json').write_text(json.dumps(dict(free=free,direct=direct,validation=validation,differences=differences),allow_nan=False,indent=1)+'\n')
    assert all(validation.values())
if __name__=='__main__':score()
