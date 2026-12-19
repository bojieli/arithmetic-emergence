import subprocess,json,sys
from pathlib import Path
def cmd():
    return ['ssh','-T','-o','ServerAliveInterval=20','-o','ServerAliveCountMax=6','-o','BatchMode=yes','cloudml','''set -eu
export CUDA_VISIBLE_DEVICES=1
export PATH=/usr/local/cuda/bin:$PATH
d=$(mktemp -d /tmp/r319fine.XXXXXXXX)
trap 'rm -f "$d/triad.cu" "$d/run";rmdir "$d"' EXIT
nvidia-smi -i 1 --query-gpu=index,name,memory.free --format=csv >&2
cat > "$d/triad.cu" <<'ENDCODE'
'''+Path('fine.cu').read_text()+'''
ENDCODE
nvcc -arch=native -O3 -std=c++17 "$d/triad.cu" -o "$d/run" -lcufft
"$d/run" 1797218400
''']
