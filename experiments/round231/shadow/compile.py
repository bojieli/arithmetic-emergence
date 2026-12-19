from pathlib import Path
import subprocess,sys
def remote(skip=False):
    src=Path('ledger.cu').read_text()
    for name in ('common.cuh','local.cuh','spectral.cuh','shadow.cuh'):
        src=src.replace('#include "'+name+'"',Path(name).read_text())
    return """set -eu
export CUDA_VISIBLE_DEVICES=1
export PATH=/usr/local/cuda/bin:$PATH
d=$(mktemp -d /tmp/r231.XXXXXXXX)
trap 'rm -f "$d/ledger.cu" "$d/run"; rmdir "$d"' EXIT
nvidia-smi -i 1 --query-gpu=index,name,memory.free --format=csv >&2
cat > "$d/ledger.cu" <<'ENDCODE'
"""+src+"""
ENDCODE
nvcc -arch=native -O3 -std=c++17 -Xcompiler -Wno-deprecated-declarations "$d/ledger.cu" -o "$d/run" -lcufft
"""+('' if skip else '"$d/run"\n')
def cmd(skip=False):return ['ssh','-T','-o','BatchMode=yes','cloudml',remote(skip)]
if __name__=='__main__':subprocess.run(cmd(True),check=True)
