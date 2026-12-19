from metrics import *
from gpu import jobs
from response import C
import hashlib
def result():
    for line in Path('protocol.sha256').read_text().splitlines():
        sha,f=line.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    trials={};curves={}
    for name,c in jobs().items():
        a,r=analysis(name,18)
        assert c==r['configuration']
        curves[name]=a
        r['predicted_fraction']=(1-c['filter']*c['eigen']/C)**2
        r['actual_fraction']=r['firstSource']/r['first_M']
        r['impulse']=impulse(a,c)
        r['snapshots']={j:a[j] for j in (0,1,8,16,32,64,128,200,400) if j in a}
        trials[name]=r
    for name,r in trials.items():
        mode=name.split('_')[0]
        c=r['configuration']
        if not c['gamma']:continue
        zero=mode+'_0_1'
        r['max_vs_zero']=compare(curves[name],curves[zero],400)
        if r['survived']:
            r['relative_velocity']=r['tail']['velocity']/trials[zero]['tail']['velocity']-1
        k=mode+'_1_0'
        if k in trials and c['filter']:
            r['actual_weak_ratio']=r['firstSource']/trials[k]['firstSource']
            if 128 in r['impulse'] and 128 in trials[k]['impulse']:
                r['actual_weak_impulse_ratio']=r['impulse'][128]['direct']/trials[k]['impulse'][128]['direct']
                r['actual_weak_response_ratio']=r['impulse'][128]['response']/trials[k]['impulse'][128]['response']
    return trials
if __name__=='__main__':
    d=result()
    for k,r in d.items():
        print(k,r['last_tick'],*(round(a,7) for a in [r['actual_fraction'],r['predicted_fraction'],r['peak'],r['last']['core'],r.get('actual_weak_impulse_ratio',0),r.get('actual_weak_response_ratio',0)]))
    Path('results.json').write_text(json.dumps(d,indent=1,allow_nan=False)+'\n')
