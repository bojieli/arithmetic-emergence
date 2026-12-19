from submit import check as verify_inputs,simulate
from settings import *
from score import observation
from analysis import compare,read
from datetime import datetime,timezone
def cases():
    return {f'wideg{round(g*1000)}':dict(config(2,120,0.,g,24,45,True,.1),matched=True) for g in (0.,.032)}
def run(acquire=False):
    verify_inputs()
    narrow=json.loads(Path('results.json').read_text())['direct']
    table=json.loads(Path('match.json').read_text())['md2L120']['times']
    stats={}
    for name,c in cases().items():
        if acquire:simulate({name:c})
        a,stop=read(c,name)
        assert stop==None
        p=[v['paths']['nominal']for v in a]
        z=[min(v['intensity'],v['charge'])for v in p]
        q=min(z[294:394]);v=q-narrow[name.replace('wide','r1')]['floor']
        obs=observation(a)
        w=dict(floor=q,passed=q>.5 and abs(v)<.005 and obs['focus_min']>0,
          samples=sum(t>.5 for t in z[294:394]),difference=v,phase=obs,action=max(abs(t['Q']/a[0]['Q']-1)for t in a),
          earliest=min(j/10 for j,x in enumerate(z)if x>.5),latest=max(j/10 for j,x in enumerate(z)if x>.5),
          checks={t:[p[round(float(t)*10)][m]for m in ('intensity','charge')]for t in table})
        if not c['gamma']:
            y,_=read(c,'md2L120',True);ref=a
            w['error']=compare(a,y)
            w['sphere_error']=max(abs(p[round(float(t)*10)][key]-d[key])for t,d in table.items()for key in d)
            assert w['sphere_error']<1e-7 and max(w['error']['signal'].values())<1e-7 and w['error']['action']<1e-8
        else:
            w['change']=max(abs(x['paths']['nominal'][k]-y['paths']['nominal'][k])for x,y in zip(a,ref)for k in ('intensity','charge'))
        stats[name]=w
        print(name,q,v,w['passed'],w.get('change'),flush=True)
        Path('larger.json').write_text(json.dumps(stats,indent=1)+'\n')
if __name__=='__main__':
    if 'timed' in sys.argv and (datetime(2026,12,14,0,30,tzinfo=timezone.utc)-datetime.now(timezone.utc)).total_seconds()<540:raise SystemExit('insufficient time')
    run('timed' in sys.argv or 'acquire' in sys.argv)
