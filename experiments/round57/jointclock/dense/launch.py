import subprocess,sys,hashlib
from pathlib import Path
remote="""set -eu
export CUDA_VISIBLE_DEVICES=1
export PATH=/usr/local/cuda/bin:$PATH
nvidia-smi -i 1 --query-gpu=index,name,memory.free --format=csv >&2
d=$(mktemp -d /tmp/r57dense.XXXXXXXX)
trap 'rm -f "$d/clock.cu" "$d/clock"; rmdir "$d"' EXIT
cat > "$d/clock.cu"
nvcc -O3 -std=c++17 -arch=native "$d/clock.cu" -o "$d/clock"
"$d/clock" """
for h in Path('protocol.sha256').read_text().splitlines():
 x,y=h.split();assert hashlib.sha256(Path(y).read_bytes()).hexdigest()==x
for d in (-1,-2,0,1,2):
 p=Path(f'axis{d}.txt')
 if p.exists():continue
 tmp=p.with_suffix('.tmp')
 with tmp.open('wb') as f:
  subprocess.run(['ssh','-T','-o','BatchMode=yes','cloudml',remote+f'{max(0,d)} {0 if d<0 else .35} {283 if d==-2 else 300}'],input=Path('clock.cu').read_bytes(),stdout=f,check=True)
 tmp.rename(p)
 print(p,flush=True)
