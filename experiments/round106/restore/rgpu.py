from pathlib import Path
import tempfile,subprocess,time,sys
from rplan import *
def run(n,center,precision,ids):
    prefix=f'r{n}_{center}_{precision}'
    source=f'#define BOX {n}\n#define CENTER {center}\n#define SCALE {2**precision}.\n#define OFFSET {offset[n]}\n#define KEY {seeds[center]}u\n'+Path('refined.cu').read_text()
    command="""set -eu
export CUDA_VISIBLE_DEVICES=3
nvidia-smi -i 3 --query-gpu=index,name,memory.free --format=csv >&2
d=$(mktemp -d /tmp/restore106.XXXXXXXX)
trap 'rm -rf "$d"' EXIT
cd "$d"
cat >sim.cu <<'SOURCE'
"""+source+"""
SOURCE
/usr/local/cuda/bin/nvcc -arch=native -O3 sim.cu -o sim
./sim """+' '.join(f'{i} {modes[i][1]}' for i in ids)+'\n'
    with tempfile.TemporaryDirectory(dir='.') as temp:
        stream=Path(temp)/'stream'
        t0=time.monotonic()
        with stream.open('wb') as f,Path(prefix+'.log').open('wb') as log:
            subprocess.run(['ssh','-o','BatchMode=yes','cloudml','bash -s'],input=command.encode(),stdout=f,stderr=log,check=True)
        chunks={i:bytearray() for i in ids}
        with stream.open('rb') as f:
            for j in range(8):
                for i in ids:
                    size=36*672*8
                    data=f.read(size);assert len(data)==size
                    chunks[i].extend(data)
            assert not f.read()
        for i,chunk in chunks.items():Path(f'{prefix}_{i}.bin').write_bytes(chunk)
        print(prefix,ids,round(time.monotonic()-t0,1),flush=True)
if __name__=='__main__':
    subprocess.run(['shasum','-a','256','-c','refine.sha256'],check=True)
    for (n,c),ids in config.items():
        if len(sys.argv)==1 or int(sys.argv[1])==n:run(n,c,24,ids)
