from foundation import *
import subprocess,sys
remote="""set -eu
export CUDA_VISIBLE_DEVICES=1
export PATH=/usr/local/cuda/bin:$PATH
nvidia-smi -i 1 --query-gpu=index,name,memory.free --format=csv >&2
d=$(mktemp -d /tmp/r72elliptic.XXXXXXXX)
trap 'rm -f "$d/clock.cu" "$d/clock"; rmdir "$d"' EXIT
cat > "$d/clock.cu"
nvcc -O3 -std=c++17 -arch=native "$d/clock.cu" -o "$d/clock"
"$d/clock" """
speeds=[21,32,44]
ages=[170,250]

import time
if __name__=='__main__':
 verify('protocol')
 stage=sys.argv[1]
 assert stage in ['spatial','truth']
 if stage=='truth':verify('freeze')
 for line in Path('cases.txt').read_text().splitlines():
  i,wx,wy,amp,v,rot=line.split()[:6]
  name=stage+i
  p=Path(name+'.txt')
  if p.exists():continue
  tmp=p.with_suffix('.tmp')
  start=time.monotonic()
  with tmp.open('wb') as f:
   subprocess.run(['ssh','-T','-o','BatchMode=yes','cloudml',remote+f'0 {float(v)} 230 0 {float(amp)} {float(wx)} {float(wy)} {int(rot)}'],input=Path(stage+'.cu').read_bytes(),stdout=f,check=True)
  with open("times.log","a") as f:print(name,time.monotonic()-start,file=f)
  tmp.rename(p);print(p,flush=True)
