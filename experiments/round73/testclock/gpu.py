from response import *
import subprocess,sys
def main():
 a=json.loads(Path('gpu_input.json').read_text())
 if '--generate' in sys.argv:
  data=''.join(f"{r['q']} {r['previous'][0]} {r['previous'][1]}\n"+''.join(f'{x} {y}\n' for row in r['background'] for x,y in row) for r in a)
  remote="""set -eu
export CUDA_VISIBLE_DEVICES=1
export PATH=/usr/local/cuda/bin:$PATH
nvidia-smi -i 1 --query-gpu=index,name,memory.free --format=csv >&2
d=$(mktemp -d /tmp/r73clock.XXXXXXXX)
trap 'rm -f "$d/check.cu" "$d/check"; rmdir "$d"' EXIT
cat > "$d/check.cu" <<'ENDCODE'
"""+Path('check.cu').read_text()+"""
ENDCODE
nvcc -O3 -std=c++17 -arch=native "$d/check.cu" -o "$d/check"
"$d/check"
"""
  b=subprocess.check_output(['ssh','-T','-o','BatchMode=yes','cloudml',remote],input=data,text=True)
  Path('gpu.txt').write_text(b)
 v=[complex(*map(float,line.split())) for line in Path('gpu.txt').read_text().splitlines()]
 assert len(v)==2*4097*4
 results=[]
 for j,r in enumerate(a):
  worst=0
  for t,row in enumerate(r['trace']):
   for k in range(4):
    p=4*(k//2)
    z=complex(*row[p:p+2])+(-1)**k*complex(*row[p+2:p+4])
    worst=max(worst,abs(z-v[j*4097*4+4*t+k]))
  assert worst<1e-8
  results.append(dict(phi=r['phi'],worst=worst))
 print(results)
 Path('gpu.json').write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__':main()
