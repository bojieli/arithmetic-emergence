from pathlib import Path
import json
from statistics import fmean
from math import sqrt
def span(seq):
    r=list(seq)
    return [min(r),max(r)]
def summarize(a):
    rows=list(a)
    msg=dict(n=len(rows),pass_joint=sum(bool(q.get('passes'))for q in rows),pass_time=sum(q.get('timing_pass',False)for q in rows),
         pass_history=sum(q['accepted']==99 for q in rows),min_positive=min(q['positive']for q in rows),
         proper_preferred=sum(q['proper']['rms']<q['leading']['rms']for q in rows),
         leading_preferred=sum(q['proper']['rms']>q['leading']['rms']for q in rows),
         proper_beats_classical=sum(q['proper']['rms']<q['classical']['rms']for q in rows),
         peak_age_error=max(q['proper']['relative']for q in rows),minimum_signal=min(q['clock']['minamp']for q in rows),
         maximum_step_speed=max(max(abs(q['min_v']),abs(q['max_v']))for q in rows))
    if not any(q.get('passes')!=None for q in rows):msg['pass_joint']=None
    for key in ('ratio','accepted','floor','resultant','min_ratio','max_ratio','measured','predicted'):
        available=[q[key]for q in rows if q.get(key)!=None]
        if available:msg[key]=span(available)
    for key in ('proper','leading','classical'):
        msg[key+'_rms']=span(q[key]['rms']for q in rows)
    return msg
def run():
    a=json.loads(Path('results.json').read_text())
    z=json.loads(Path('linear.json').read_text())
    assert not a['unrun'] and len(a['trials'])==36 and len(a['pairs'])==32
    trials=a['trials'];tests=a['tests'];active=a['deviations'];pairs=a['pairs']
    assert len(tests)==len(active)==18 and all(s['ok']for s in tests.values())
    out={}
    out['quality']=dict(drift=max(t['drift']for t in trials.values()),peak=max(t['peak']for t in trials.values()),
       negative=max(t['negative']for t in trials.values()),mu=max(t['mu']for t in trials.values()),
       action=max(t['action']for t in tests.values()),sphere=max(t['sphere']for t in tests.values()),
       signal=max(max(t['signal'].values())for t in tests.values()),
       nonlinear_signal=max(max(t['signal'].values())for t in active.values()),
       nonlinear_power=max(t['power']for t in active.values()),
       nonlinear_ratio=max(abs(row['charge']['ratio']-pairs[n[:-2]+'0']['charge']['ratio'])for n,row in pairs.items()if n in active),
       free_ratio=max(abs(row['charge']['ratio']-z['pairs'][n]['charge']['ratio'])for n,row in pairs.items()if n in tests))
    for kind in ('boost','shift'):
        b=out[kind]={}
        for key in ('charge','projected','intensity','nominal','axis'):
            b[key]=summarize(d[key]for n,d in pairs.items()if kind in n)
        b['checkpoints']={n:dict(ratio=d['charge']['ratio'],accepted=d['charge']['accepted'],mean=d['charge']['mean'],check=[d['charge']['history'][i]for i in (9,90,99)])for n,d in pairs.items()if kind in n}
        b['fine']=summarize(d['charge'] for n,d in z['pairs'].items()if n.startswith('d8')and kind in n)
    Path('audit.json').write_text(json.dumps(out,allow_nan=False,indent=1)+'\n')
    print(out['quality'])
    for label in ('boost','shift'):
        print(label)
        for key,z in out[label].items():
            if key=='checkpoints':continue
            print(key,z['pass_joint'],z.get('ratio'),z['accepted'],z.get('floor'),z['proper_preferred'],z['proper_beats_classical'])
if __name__=='__main__':run()
