from cases import *
import time,subprocess,sys
remote="""set -eu
export CUDA_VISIBLE_DEVICES=1
export PATH=/usr/local/cuda/bin:$PATH
nvidia-smi -i 1 --query-gpu=index,name,memory.free --format=csv >&2
d=$(mktemp -d /tmp/r108local.XXXXXXXX)
trap 'rm -f "$d/force.cu" "$d/force"; rmdir "$d"' EXIT
cat > "$d/force.cu" <<'ENDCODE'
"""+Path('force.cu').read_text()+"""
ENDCODE
nvcc -O3 -std=c++17 -arch=native "$d/force.cu" -o "$d/force"
"$d/force"
"""
def verify():
 for line in Path('protocol.sha256').read_text().splitlines():
  h,p=line.split()
  assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
def run(c):
 i=c['i'];p=Path(f'raw{i}.txt')
 if p.exists():return
 tmp=p.with_suffix('.tmp')
 data=' '.join(map(str,[i,c['m'],c['steps'],c['r'],c['width'],c['q'],c['amp'],c['speed'],c['frequency'],*c['previous'],c['ramp'],c['hold'],c['bg'],c['j'],c['bx'],c['bw'],*c["cell"],c["target"],c["q2"],c["v2"],*c["previous2"],*c["cell2"],c["gamma"],c["strength"]]))+'\n'
 start=time.monotonic()
 with tmp.open('w') as f:subprocess.run(['ssh','-T','-o','BatchMode=yes','cloudml',remote],input=data,stdout=f,text=True,check=True)
 assert len(tmp.read_text().splitlines())==c['steps']//8+1
 tmp.rename(p)
 with open('times.log','a') as f:print(i,time.monotonic()-start,file=f)
if __name__=='__main__':
 verify()
 for c in cases():run(c)
