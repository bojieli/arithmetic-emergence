import subprocess,sys,json,hashlib
from pathlib import Path
remote="""set -eu
export CUDA_VISIBLE_DEVICES=0
export PATH=/usr/local/cuda/bin:$PATH
nvidia-smi -i 0 --query-gpu=index,name,uuid,memory.free --format=csv >&2
nvcc --version >&2
d=$(mktemp -d /tmp/round56write.XXXXXXXX)
trap 'rm -f "$d/write.cu" "$d/run"; rmdir "$d"' EXIT
cat > "$d/write.cu"
nvcc -O3 -std=c++17 -arch=native "$d/write.cu" -o "$d/run"
"$d/run" """
if __name__=='__main__':
    assert hashlib.sha256(Path('protocol.md').read_bytes()).hexdigest()==Path('protocol.sha256').read_text().split()[0]
    for extended in (0,1):
        for d in range(3):
            file=f'axis{d}_extended{extended}.txt'
            with open(file+'.part','wb') as f:
                subprocess.run(['ssh','-T','-o','BatchMode=yes','-o','ConnectTimeout=8','cloudml',remote+f'{d} {extended}'],input=Path('write.cu').read_bytes(),stdout=f,check=True)
            Path(file+'.part').replace(file)
