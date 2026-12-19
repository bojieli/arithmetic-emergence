import subprocess,sys,json,hashlib
from pathlib import Path
remote="""set -eu
export CUDA_VISIBLE_DEVICES=0
export PATH=/usr/local/cuda/bin:$PATH
nvidia-smi -i 0 --query-gpu=index,name,uuid,memory.free --format=csv >&2
nvcc --version >&2
d=$(mktemp -d /tmp/round55passage.XXXXXXXX)
trap 'rm -f "$d/passage.cu" "$d/run"; rmdir "$d"' EXIT
cat > "$d/passage.cu"
nvcc -O3 -std=c++17 -arch=native "$d/passage.cu" -o "$d/run"
"$d/run" """
times=[3,5,25,50,100,120]
def args(d,save):
    positions={}
    for line in Path('../../round52/mobile/primary.txt').read_text().splitlines():
        m,h,n,g,axis,v,e,t,*q=map(float,line.split())
        if g==0 and axis==d and v==.35 and e==.004:positions[int(t)]=[z*5 for z in q[:2]]
    xy=[round(v) for v in positions[60]]
    points=[]
    for k in times:
        j=k//5+60; f=k%5/5
        points.extend((1-f)*a+f*b for a,b in zip(positions[j],positions[j+1]))
    return [d,*xy,int(save),*points]
if __name__=='__main__':
    assert hashlib.sha256(Path('protocol.md').read_bytes()).hexdigest()==Path('protocol.sha256').read_text().split()[0]
    for save in (True,False):
        for d in range(3):
            file=(f'checkpoint{d}.bin' if save else f'history{d}.txt')
            params=args(d,save)
            Path(file+'.args').write_text(' '.join(map(str,params))+'\n')
            with open(file+'.part','wb') as f:
                subprocess.run(['ssh','-T','-o','BatchMode=yes','-o','ConnectTimeout=8','cloudml',remote+' '.join(map(str,params))],input=Path('passage.cu').read_bytes(),stdout=f,check=True)
            Path(file+'.part').replace(file)
