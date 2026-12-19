from foundation import *
import subprocess,sys
remote="""set -eu
export CUDA_VISIBLE_DEVICES=1
export PATH=/usr/local/cuda/bin:$PATH
nvidia-smi -i 1 --query-gpu=index,name,memory.free --format=csv >&2
d=$(mktemp -d /tmp/r63clock.XXXXXXXX)
trap 'rm -f "$d/clock.cu" "$d/clock"; rmdir "$d"' EXIT
cat > "$d/clock.cu"
nvcc -O3 -std=c++17 -arch=native "$d/clock.cu" -o "$d/clock"
"$d/clock" """
speeds=[25,38,47]
ages=[190,270]
def acquire(name,axis,speed,age,prefix):
 p=Path(name+'.txt')
 if p.exists():return
 tmp=p.with_suffix('.tmp')
 with tmp.open('wb') as f:
  subprocess.run(['ssh','-T','-o','BatchMode=yes','cloudml',remote+f'{axis} {speed/100} {age} {prefix}'],input=Path('clock.cu').read_bytes(),stdout=f,check=True)
 tmp.rename(p);print(p,flush=True)
if __name__=='__main__':
 verify('protocol')
 stage=sys.argv[1]
 if stage=='early':
  for s in speeds:
   for d in [0,1,2]:acquire(f'early{s}_{d}',d,s,270,1)
 elif stage=='late':
  verify('freeze')
  for s in speeds:
   for d in [0,1,2]:
    for age in ages:acquire(f'late{s}_{d}_{age}',d,s,age,0)
