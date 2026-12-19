import json,sys
from statistics import mean
from pathlib import Path

def records(f):
    return [json.loads(l) for l in open(f) if l.endswith('\n') and l.strip()]

for p in sys.argv[1:]:
    d=records(p)
    a=d.pop(0)
    name=a['out'].split('/')[-1]
    assert a['pin']==1 and a['rule']==('rev' if name=='rev44' else 'orig')
    assert all(r['t']==10*i for i,r in enumerate(d))
    print(name,a['rule'],a['ic'],a['N'],a['dt'],a['noise'],d[-1]['t'])
    if name in ('j44','j38'):
        ref=records('../../round442/review/j44.jsonl')[1:] if name=='j44' else None
        rows=json.loads(Path('../../round442/box/snapshot.jsonl').read_text().splitlines()[0])[1]
        def trace(r):return r['t'],r['N1']+r['N2'],r['E'],r.get('nl')
        matches=[trace(r)==(trace(ref[i]) if ref else (*rows[i][:3],None if rows[i][4] is None else len(rows[i][4]))) for i,r in enumerate(d)]
        print('exact replay',sum(matches),'/',len(matches))
    full=[r for r in d if 'nl' in r]
    for start,end in [(0,10000),(10000,20001)]:
        for found in [True,False]:
            g=[r for r in full if bool(r['nl'])==found and start<=r['t']<end]
            if not g:continue
            print('start',start,'detected',found,'count',len(g),'above25%',sum(r['Em25']>.25*d[0]['E'] for r in g))
            for key in ['Ec15','Ec25','Em25','Ec40']:
                v=[r[key]/d[0]['E'] for r in g]
                print(key,'min/mean/max %.4f %.4f %.4f'%(min(v),mean(v),max(v)))
    for t in range(0,20000,5000):
        g=[r for r in full if t<=r['t']<t+5000]
        if g:
            print('block',t,len(g),'mean I %.4f Q %.4f Ec25/E0 %.4f Em25/E0 %.4f Em40/E0 %.4f'%tuple(mean(v) for v in zip(*[(r['N2']-4*r['N1'],r['N1']+r['N2'],r['Ec25']/d[0]['E'],r['Em25']/d[0]['E'],r['Em40']/d[0]['E']) for r in g])))
    r=full[-1]
    print('last',r['t'],r['nl'],r['imax25'],r['Em25']/d[0]['E'],r['Em40']/d[0]['E'])
