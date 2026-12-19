from pathlib import Path
import tempfile,subprocess,time,hashlib,sys,json
from cases import settings
modes={400:list(range(22)),500:[0,2,6,8,10,11,13,14,15]}
keys={400:1845170039,500:3189304783}
def run(n,ids):
    source=f'#define BOX {n}\n#define OFFSET {0 if n==400 else 1000}\n#define KEY {keys[n]}u\n'+Path('test.cu').read_text()
    command="""set -eu
export CUDA_VISIBLE_DEVICES=3
nvidia-smi -i 3 --query-gpu=index,name,memory.free --format=csv >&2
d=$(mktemp -d /tmp/coherence104.XXXXXXXX)
trap 'rm -rf "$d"' EXIT
cd "$d"
cat >sim.cu <<'SOURCE'
"""+source+"""
SOURCE
/usr/local/cuda/bin/nvcc -arch=native -O3 sim.cu -o sim
./sim """+' '.join(f'{i} {settings[i][1]}' for i in ids)+'\n'
    with tempfile.TemporaryDirectory(dir='.') as temp:
        stream=Path(temp)/'stream'
        t0=time.monotonic()
        with stream.open('wb') as f,Path(f'{n}_{ids[0]}.log').open('wb') as log:
            subprocess.run(['ssh','-o','BatchMode=yes','cloudml','bash -s'],input=command.encode(),stdout=f,stderr=log,check=True)
        chunks={i:bytearray() for i in ids}
        with stream.open('rb') as f:
            for j in range(8):
                for i in ids:
                    size=36*34*(502 if i==0 else 32)*8
                    data=f.read(size);assert len(data)==size
                    chunks[i].extend(data)
            assert not f.read()
        for i,chunk in chunks.items():
            if i==0:
                base=Path(f'../../round102/trigger/{n}.bin').read_bytes()
                if base!=chunk:
                    Path(f'{n}_mismatch.bin').write_bytes(chunk)
                    raise RuntimeError('clean mismatch')
                Path(f'{n}_clean.sha256').write_text(f'{hashlib.sha256(chunk).hexdigest()}  ../../round102/trigger/{n}.bin\n')
            else:Path(f'{n}_{i}.bin').write_bytes(chunk)
        print(n,ids,round(time.monotonic()-t0,1),flush=True)
if __name__=='__main__':
    subprocess.run(['shasum','-a','256','-c','protocol.sha256'],check=True)
    n=int(sys.argv[1])
    run(n,[int(i) for i in sys.argv[2:]] or modes[n])
