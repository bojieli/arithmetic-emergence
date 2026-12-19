from datetime import datetime,timezone
from refine import *
import os
def rem():return (datetime(2026,12,14,3,25,tzinfo=timezone.utc)-datetime.now(timezone.utc)).total_seconds()
if __name__=='__main__':
    while rem()>3600:
        try:os.kill(int(sys.argv[1]),0)
        except ProcessLookupError:break
        time.sleep(30)
    check()
    assert not list(Path('..').glob('*.part'))
    d=json.loads(Path('../results.json').read_text())
    assert not d['unrun'] and all(z['ok']for z in d['tests'].values())
    phases=[('direct',{name:c for name,c in jobs(0).items()if not c['gamma']and abs(c['velocity'])<.3})]
    for j in (0,1):phases.append(('direct',{k:c for k,c in jobs(j).items()if c['gamma']}))
    for g in (0.,.032):phases.append(('finedirect',{k:c for k,c in small(4).items()if c['gamma']==g}))
    for j in (2,3):phases.append(('direct',{k:c for k,c in jobs(j).items()if c['gamma']}))
    for i,(mode,cases)in enumerate(phases):
        for name,c in cases.items():
            if Path(name+'.txt').exists():continue
            if c['d']==4:cost=400 if c['gamma']else 240
            elif c['period']==90:cost=130
            else:cost=280
            if rem()<cost+120:
                print('insufficient time',name,rem(),flush=True);raise SystemExit(0)
            print(i,name,rem(),flush=True)
            simulate({name:c})
            subprocess.run([sys.executable,'scores.py',mode],check=True,stdout=subprocess.DEVNULL)
