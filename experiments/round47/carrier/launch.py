import subprocess,sys
from pathlib import Path
scans={
"baseline":[(20,121,240),(30,121,240),(40,121,240),(80,121,240),(20,241,240),(20,481,240),(80,241,240),(80,481,240),(160,481,240)],
"large":[(160,241,480),(160,481,480),(160,961,480),(320,481,480)],
"fast":[(40,121,240),(80,481,240),(160,481,240)]}
remote="""set -eu
export CUDA_VISIBLE_DEVICES=0
export PATH=/usr/local/cuda/bin:$PATH
nvidia-smi -i 0 --query-gpu=index,name,uuid,memory.free --format=csv >&2
nvcc --version >&2
d=$(mktemp -d /tmp/round47carrier.XXXXXXXX)
trap 'rm -f "$d/carrier.cu" "$d/run"; rmdir "$d"' EXIT
cat > "$d/carrier.cu"
nvcc -O3 -std=c++17 -arch=native "$d/carrier.cu" -o "$d/run"
"$d/run" """
if __name__=='__main__':
    sweep=sys.argv[1]
    if sweep.startswith(("amp","bit")):
        eps=float(sweep[3:])/1000
        assert 0<abs(eps)<.1
        remote=remote.replace('export CUDA',f'export TAG_EPS={eps}\nexport CUDA')
        scans[sweep]=[(40,241,720),(80,481,720)]
    jobs=[(m,n,v,t) for m,n,t in scans[sweep] for v in ([0,.5,.6] if sweep=='fast' else [0,.4])]
    if sweep.startswith('bit'):
        jobs=[(m,n,v,720) for m,n in [(40,241),(80,481)] for v in ([0,.4,.6] if eps<0 else [.6])]
    args=' '.join(' '.join(map(str,q)) for q in jobs)
    with open(sweep+'.txt.part','wb') as f:
        subprocess.run(['ssh','-T','-o','BatchMode=yes','-o','ConnectTimeout=8','cloudml',remote+args],input=Path('carrier.cu').read_bytes(),stdout=f,check=True)
    Path(sweep+'.txt.part').replace(sweep+'.txt')
