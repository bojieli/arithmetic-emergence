import subprocess,sys,json,hashlib
from pathlib import Path
remote="""set -eu
export CUDA_VISIBLE_DEVICES=0
export PATH=/usr/local/cuda/bin:$PATH
nvidia-smi -i 0 --query-gpu=index,name,uuid,memory.free --format=csv >&2
nvcc --version >&2
d=$(mktemp -d /tmp/round49direction.XXXXXXXX)
trap 'rm -f "$d/direction.cu" "$d/run"; rmdir "$d"' EXIT
cat > "$d/direction.cu"
nvcc -O3 -std=c++17 -arch=native "$d/direction.cu" -o "$d/run"
"$d/run" """
def jobs(stage):
    if stage=='check':
        return [(80,80,481,120,0,0,.4,.01)]
    cases=[]
    for mode in range(4):
        if stage=='screen':
            params=(80,40,80,120)
            tests=[(d,v) for d in range(3) for v in (.2,.4,.6)]
            amps=(.01,.003,-.003)
        elif stage=='validation':
            params=(200,60,200,360)
            winners=json.load(open('screen.json'))['winners']
            tests=sorted(set((q['axis'],v) for q in winners if q['mode']==mode for v in (q['v'],.4)))
            amps=(.003,-.003)
        else:raise ValueError(stage)
        for d,v in [(0,0)]+tests:
            for eps in amps:cases.append((*params,mode,d,v,eps))
    return cases
if __name__=='__main__':
    stage=sys.argv[1]
    assert hashlib.sha256(Path('preregistration.md').read_bytes()).hexdigest()==Path('preregistration.sha256').read_text().split()[0]
    if stage!='check':subprocess.run([sys.executable,'check.py'],check=True)
    args=' '.join(' '.join(map(str,q)) for q in jobs(stage))
    Path(stage+'.args').write_text(args+'\n')
    with open(stage+'.txt.part','wb') as f:
        subprocess.run(['ssh','-T','-o','BatchMode=yes','-o','ConnectTimeout=8','cloudml',remote+args],input=Path('direction.cu').read_bytes(),stdout=f,check=True)
    Path(stage+'.txt.part').replace(stage+'.txt')
