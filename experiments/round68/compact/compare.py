"""Match archived R65 trial summaries by geometry and operands."""
from pathlib import Path
import json
def rows(name):
    return {(g['axis'],g['mode']):{(t['a'],t['b']):t for t in g['trials']} for g in json.loads(Path(name).read_text())}
def compare():
    before=rows('baseline.json');after=rows('results.json')
    assert before.keys()==after.keys()
    out=[]
    print('Axis R S | N | Sends saved % | Exterior saved % | Lower work | Lower error | Strong before | Strong now')
    print('---|---:|---:|---:|---:|---:|---:|---:')
    for (axis,mode),old in before.items():
        new=after[axis,mode]
        assert old.keys()==new.keys()
        trials=[]
        for key,s in old.items():
            t=new[key]
            assert t['ref_speed']==s['ref_speed'] and s['ref_tag_gain']==t['ref_tag_gain']
            saved=s['moved_sites']-t['moved_sites']
            assert saved>0 and saved==s['exterior_moves']-t['exterior_moves']
            trials.append(dict(a=key[0],b=key[1],saved=saved,saving=saved/s['moved_sites'],
                             exterior_saving=saved/s['exterior_moves'],work_delta=t['regional_gross']-s['regional_gross'],
                             error_delta=t['error']-s['error'],before=s['balanced_success'],after=t['balanced_success']))
        sm=sum(t['saved'] for t in trials)
        result=dict(axis=axis,mode=mode,n=len(trials),saved=sm,fraction=sm/sum(t['moved_sites'] for t in old.values()),
                   exterior_fraction=sm/sum(t['exterior_moves'] for t in old.values()),
                   lower_work=sum(t['work_delta']<0 for t in trials),lower_error=sum(t['error_delta']<0 for t in trials),
                   strong_before=sum(t['before'] for t in trials),strong_after=sum(t['after'] for t in trials),trials=trials)
        out.append(result)
        print(' | '.join(map(str,[f"{'D' if axis else 'X'} {mode//100} {mode%100}",result['n'],
                    '%.3f'%(100*result['fraction']),'%.3f'%(100*result['exterior_fraction']),
                    result['lower_work'],result['lower_error'],result['strong_before'],result['strong_after']])))
    return out
if __name__=='__main__': Path('comparison.json').write_text(json.dumps(compare(),indent=1)+'\n')
