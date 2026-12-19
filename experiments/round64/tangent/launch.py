from foundation import *
import subprocess,sys
remote="""set -eu
export CUDA_VISIBLE_DEVICES=1
export PATH=/usr/local/cuda/bin:$PATH
nvidia-smi -i 1 --query-gpu=index,name,memory.free --format=csv >&2
d=$(mktemp -d /tmp/r64tangent.XXXXXXXX)
trap 'rm -f "$d/clock.cu" "$d/clock"; rmdir "$d"' EXIT
cat > "$d/clock.cu"
nvcc -O3 -std=c++17 -arch=native "$d/clock.cu" -o "$d/clock"
"$d/clock" """
speeds=[21,32,44]
ages=[170,250]
def acquire(name,axis,speed,age,stage):
 p=Path(name+'.txt')
 if p.exists():return
 tmp=p.with_suffix('.tmp')
 start=time.monotonic()
 with tmp.open('wb') as f:
  subprocess.run(['ssh','-T','-o','BatchMode=yes','cloudml',remote+f'{axis} {speed/100} {age} 0'],input=Path(stage+'.cu').read_bytes(),stdout=f,check=True)
 with open("times.log","a") as f:print(name,time.monotonic()-start,file=f)
 tmp.rename(p);print(p,flush=True)

import time
if __name__=='__main__':
 verify('protocol')
 stage=sys.argv[1]
 assert stage in ['spatial','truth']
 if stage=='truth':verify('freeze')
 for s in speeds:
  for d in [0,1,2]:
   for age in ages:acquire(f'{stage}{s}_{d}_{age}',d,s,age,stage)
