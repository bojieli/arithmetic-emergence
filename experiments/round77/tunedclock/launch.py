from design import *
import subprocess,time,sys
remote="""set -eu
export CUDA_VISIBLE_DEVICES=1
export PATH=/usr/local/cuda/bin:$PATH
nvidia-smi -i 1 --query-gpu=index,name,memory.free --format=csv >&2
d=$(mktemp -d /tmp/r77clock.XXXXXXXX)
trap 'rm -f "$d/clock.cu" "$d/clock"; rmdir "$d"' EXIT
cat > "$d/clock.cu" <<'ENDCODE'
"""+Path('clock.cu').read_text()+"""
ENDCODE
nvcc -O3 -std=c++17 -arch=native "$d/clock.cu" -o "$d/clock"
"$d/clock"
"""
def run(i,c):
 p=Path(f'packet{i}.txt')
 if p.exists():return
 tmp=p.with_suffix('.tmp')
 data=' '.join(map(str,[i,c['m'],c['n'],c['steps'],c['r'],c['width'],c['q'],c['amp'],c['speed'],c['frequency'],*c['previous'],*c['cell']]))+'\n'
 start=time.monotonic()
 with tmp.open('w') as f:subprocess.run(['ssh','-T','-o','BatchMode=yes','cloudml',remote],input=data,stdout=f,text=True,check=True)
 tmp.rename(p)
 with open('times.log','a') as f:print(i,time.monotonic()-start,file=f)
if __name__=='__main__':
 for line in Path('protocol.sha256').read_text().splitlines():
  h,p=line.split();assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
 a=cases()
 for i in [0,10,1,2,3,4,5,6,7,8,9]:run(i,a[i])
