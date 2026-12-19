import subprocess,json,sys
from pathlib import Path
def cmd():
    return ['ssh','-T','-o','BatchMode=yes','cloudml','''set -eu
export CUDA_VISIBLE_DEVICES=1
export PATH=/usr/local/cuda/bin:$PATH
d=$(mktemp -d /tmp/r266.XXXXXXXX)
trap 'rm -f "$d/pulse.cu" "$d/run";rmdir "$d"' EXIT
nvidia-smi -i 1 --query-gpu=index,name,memory.free --format=csv >&2
cat > "$d/pulse.cu" <<'ENDCODE'
'''+Path('pulse.cu').read_text().replace('#include "params.h"',Path('params.h').read_text())+'''
ENDCODE
nvcc -arch=native -O3 -std=c++17 "$d/pulse.cu" -o "$d/run" -lcufft
"$d/run"
''']
if __name__=='__main__':
    if '--build' in sys.argv:subprocess.run(cmd(),input='',text=True,check=True)
    else:
        with open('raw.txt','x') as dest:
            subprocess.run(cmd(),input=Path('inputs.txt').read_text(),text=True,stdout=dest,check=True)
