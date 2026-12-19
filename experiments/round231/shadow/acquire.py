from symbol import *
from compile import cmd
import hashlib,datetime,time,sys
def verify():
    for m in ['protocol.sha256','scoring.sha256']:
        for line in Path(m).read_text().splitlines():
            digest,p=line.split()
            assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==digest,p
def schedule():return json.loads(Path('schedule.json').read_text())
def command(c):
    return [c['index'],c['n'],c['M'],c['W'],c['T'],int(c['law']=='full'),c['coupling'],c['width'],c['sx'],c['amp'],c['source'],c['bx'],*[t for z in c['modes'] for t in [z['q'],z['velocity'],*z['prev'],*z['cell']]]]
def file(c):return Path(f"raw{c['index']}.txt")
def start(cases):
    with subprocess.Popen(cmd(),stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1) as p:
        print(*f,*e,file=p.stdin,flush=True)
        for c in cases:
            deadline=datetime.datetime(2026,12,14,3,23,tzinfo=datetime.timezone.utc)
            lead={1:60,2:60,4:100,8:300,16:1100}[c['n']]
            if '--bounded' in sys.argv and datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(seconds=lead)>deadline:
                print('deadline before',c['index'],flush=True)
                break
            clock=time.monotonic()
            print(*command(c),file=p.stdin,flush=True)
            i=c['index'];steps=c['T']*4*c['n']+1
            head=p.stdout.readline().strip()
            assert head==f'BEGIN {i} {steps}',(head,i)
            temp=file(c).with_suffix('.tmp')
            with temp.open('w') as h:
                for j in range(steps):
                    line=p.stdout.readline()
                    assert line.startswith(f'{i} {j} ')
                    h.write(line)
            assert p.stdout.readline().strip()==f'END {i}'
            temp.rename(file(c))
            with open('times.log','a') as h:print(file(c),time.monotonic()-clock,file=h)
            print('record',i,flush=True)
        p.stdin.close();assert p.wait()==0
if __name__=='__main__':
    verify()
    pending=[c for c in schedule() if not file(c).exists()]
    if '--pilot' in sys.argv:pending=pending[:6]
    if pending:start(pending)
