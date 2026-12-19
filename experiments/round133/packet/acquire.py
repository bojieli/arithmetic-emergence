from symbol import *
import hashlib,time,sys,datetime
remote="""set -eu
export CUDA_VISIBLE_DEVICES=1
export PATH=/usr/local/cuda/bin:$PATH
nvidia-smi -i 1 --query-gpu=index,name,memory.free --format=csv >&2
d=$(mktemp -d /tmp/r133packet.XXXXXXXX)
trap 'rm -f "$d/run.cu" "$d/run"; rmdir "$d"' EXIT
cat > "$d/run.cu" <<'ENDCODE'
"""+Path('packet.cu').read_text()+"""
ENDCODE
nvcc -Xcompiler -Wno-deprecated-declarations -O3 -std=c++17 -arch=native "$d/run.cu" -o "$d/run"
"$d/run"
"""
def verify(manifest):
    for line in Path(manifest+'.sha256').read_text().splitlines():
        h,p=line.split();assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
def schedule():return json.loads(Path('schedule.json').read_text())
def command(c,full,sgn,test=False):
    i=10*c['index']+full*3+[0,1,-1].index(sgn)
    return [i,c['n'],c['M'],c['W'],c['T'],full,c['reflection'],int(test),c['width'],c['amp'],sgn*c['phi'],c['v'],*[t for z in c['modes'] for t in [z['q'],z['velocity'],*z['prev'],*z['cell']]]]
def run(path,commands,lines):
    p=Path(path)
    if p.exists():return
    data='\n'.join(' '.join(map(str,t)) for t in [[*f,*e],*commands])+'\n'
    tmp=p.with_suffix('.tmp')
    start=time.monotonic()
    with tmp.open('w') as out:subprocess.run(['ssh','-T','-o','BatchMode=yes','cloudml',remote],text=True,input=data,stdout=out,check=True)
    assert len(tmp.read_text().splitlines())==lines
    tmp.rename(p)
    with open('times.log','a') as out:print(path,time.monotonic()-start,file=out)
def tests():
    c=schedule()[0]
    cases=[dict(c,index=i,n=n,M=20,W=24) for i,n in enumerate([2,4,16])]
    run('kernel.txt',[command(d,b,s,True) for d in cases for b in [0,1] for s in [0,1,-1]],20*24*18)
if __name__=='__main__':
    if '--kernel' in sys.argv:tests()
    else:
        verify('protocol')
        for c in schedule():
            for b in [0,1]:
                if '--bounded' in sys.argv and datetime.datetime.now(datetime.timezone.utc)>datetime.datetime(2026,12,13,22,25,tzinfo=datetime.timezone.utc):sys.exit(0)
                run('raw%d_%d.txt'%(c['index'],b),[command(c,b,s) for s in [0,1,-1]],3*(c['T']+1))
