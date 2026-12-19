from symbol import *
import time,datetime,sys,hashlib
remote="""set -eu
export CUDA_VISIBLE_DEVICES=1
export PATH=/usr/local/cuda/bin:$PATH
nvidia-smi -i 1 --query-gpu=index,name,memory.free --format=csv >&2
d=$(mktemp -d /tmp/r193trans.XXXXXXXX)
trap 'rm -f "$d/run.cu" "$d/run"; rmdir "$d"' EXIT
cat > "$d/run.cu" <<'ENDCODE'
"""+Path('free.cu').read_text()+"""
ENDCODE
nvcc -Xcompiler -Wno-deprecated-declarations -O3 -std=c++17 -arch=native "$d/run.cu" -o "$d/run"
"$d/run"
"""
def verify():
    for line in Path('protocol.sha256').read_text().splitlines():
        h,p=line.split()
        assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
def schedule():return json.loads(Path('schedule.json').read_text())
def command(c,b):
    return [2*c['index']+b,c['n'],c['M'],c['W'],c['T'],b,c['probe'],c['width'],c['sx'],c['amp'],c['source'],c['bx'],c['bw'],c['v'],c['sv'],c['current'],c['sw'],*c['disp'],*[t for z in c['modes'] for t in [z['q'],z['velocity'],*z['prev'],*z['cell']]]]
def run(c,b):
    line=command(c,b)
    p=Path(f'raw{line[0]}.txt')
    if p.exists():return
    data='\n'.join(' '.join(map(str,t)) for t in [[*f,*e],line])+'\n'
    tmp=p.with_suffix('.tmp')
    start=time.monotonic()
    with tmp.open('w') as out:subprocess.run(['ssh','-T','-o','BatchMode=yes','cloudml',remote],text=True,input=data,stdout=out,check=True)
    assert len(tmp.read_text().splitlines())==c['T']*4*c['n']+1
    tmp.rename(p)
    with open('times.log','a') as out:print(p,time.monotonic()-start,file=out)
if __name__=='__main__':
    verify()
    for c in schedule():
        for b in [0,1]:
            if '--bounded' in sys.argv and datetime.datetime.now(datetime.timezone.utc)>datetime.datetime(2026,12,14,0,25,tzinfo=datetime.timezone.utc):sys.exit(0)
            run(c,b)
