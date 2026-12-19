import subprocess,sys
from pathlib import Path
def remote(label):
    cpu=label=='vacuum'
    code=Path('predict.cpp' if cpu else label+'.cu').read_text()
    code=code.replace('#include "params.h"',Path('original.h' if cpu else 'params.h').read_text())
    if not cpu:code=code.replace('#include "dual.cuh"',Path('dual.cuh').read_text())
    build='c++ -x c++ -O3 -std=c++17 "$d/run.src" -o "$d/run"' if cpu else 'nvcc -x cu -arch=native -O3 -std=c++17 "$d/run.src" -o "$d/run" -lcufft'
    return ['ssh','-T','-o','BatchMode=yes','cloudml','''set -eu
export CUDA_VISIBLE_DEVICES=1
export PATH=/usr/local/cuda/bin:$PATH
d=$(mktemp -d /tmp/r278.XXXXXXXX)
trap 'rm -f "$d/run.src" "$d/run";rmdir "$d"' EXIT
nvidia-smi -i 1 --query-gpu=index,name,memory.free --format=csv >&2
cat > "$d/run.src" <<'ENDCODE'
'''+code+'''
ENDCODE
'''+build+'''
"$d/run"
''']
if __name__=='__main__':
    which=sys.argv[1]
    files={'direct':('inputs.txt','raw.txt'),'jet':('jetinputs.txt','forecast.txt'),'vacuum':('vacuum.txt','fourier.txt')}
    source,out=files[which]
    if '--build' in sys.argv:subprocess.run(remote(which),input='',check=True,text=True)
    else:
        if which=='direct':
            subprocess.run(['shasum','-a','256','-c','forecast.sha256'],check=True)
        with open(out,'x') as f:
            subprocess.run(remote(which),input=Path(source).read_text(),text=True,stdout=f,check=True)
