import subprocess,sys,json,hashlib
from pathlib import Path
remote="""set -eu
export CUDA_VISIBLE_DEVICES=0
export PATH=/usr/local/cuda/bin:$PATH
nvidia-smi -i 0 --query-gpu=index,name,uuid,memory.free --format=csv >&2
nvcc --version >&2
d=$(mktemp -d /tmp/round51mix.XXXXXXXX)
trap 'rm -f "$d/mix.cu" "$d/run"; rmdir "$d"' EXIT
cat > "$d/mix.cu"
nvcc -O3 -std=c++17 -arch=native "$d/mix.cu" -o "$d/run"
"$d/run" """
etas=(0,.002,.01,.025,.05,.1,.25,.5,1)
def jobs(stage):
    out=[]
    if stage=='screen':shape,T,v,e,graphs=(100,30,100),150,.35,.004,(0,1,2)
    elif stage=='confirm':shape,T,v,e,graphs=(160,40,80),240,.45,.002,(0,1)
    else:raise ValueError(stage)
    for eta in etas:
        for g in graphs:
            for p in (0,1):
                out.append((*shape,T,g,0,0,.01,p,0,0,eta))
                cases=[(0,0,0),(1,0,0)] if stage=='screen' else [(1,0,0)]
                if stage=='confirm' and g==0:
                    cases += [(1,x,0) for x in range(1,5)]
                    if eta==1:cases += [(1,x,1) for x in range(1,5)]
                for d,x,c in cases:out.append((*shape,T,g,d,v,e,p,x,c,eta))
    return out
if __name__=='__main__':
    stage=sys.argv[1]
    assert hashlib.sha256(Path('preregistration.md').read_bytes()).hexdigest()==Path('preregistration.sha256').read_text().split()[0]
    args=' '.join(' '.join(map(str,q)) for q in jobs(stage))
    Path(stage+'.args').write_text(args+'\n')
    with open(stage+'.txt.part','wb') as f:
        subprocess.run(['ssh','-T','-o','BatchMode=yes','-o','ConnectTimeout=8','cloudml',remote+args],input=Path('mix.cu').read_bytes(),stdout=f,check=True)
    Path(stage+'.txt.part').replace(stage+'.txt')
