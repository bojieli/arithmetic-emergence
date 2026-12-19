import subprocess,json,sys
from pathlib import Path
def cmd():
    return ['ssh','-T','-o','BatchMode=yes','cloudml','''set -eu
export CUDA_VISIBLE_DEVICES=1
export PATH=/usr/local/cuda/bin:$PATH
d=$(mktemp -d /tmp/r247.XXXXXXXX)
trap 'rm -f "$d/triad.cu" "$d/run";rmdir "$d"' EXIT
nvidia-smi -i 1 --query-gpu=index,name,memory.free --format=csv >&2
cat > "$d/triad.cu" <<'ENDCODE'
'''+Path('triad.cu').read_text()+'''
ENDCODE
nvcc -arch=native -O3 -std=c++17 "$d/triad.cu" -o "$d/run" -lcufft
"$d/run"
''']
def line(r):return ' '.join(map(str,[r[x] for x in ('i','d','n','N','k','blend','on','eps','gamma','phi')]+r['a']+r['b']))+'\n'
if __name__=='__main__':
    rows=json.loads(Path('schedule.json').read_text())
    if '--build' in sys.argv:subprocess.run(cmd(),input='',text=True,check=True)
    else:
        with open('raw.txt','x') as dest:
            subprocess.run(cmd(),input=''.join(map(line,rows)),text=True,stdout=dest,check=True)
