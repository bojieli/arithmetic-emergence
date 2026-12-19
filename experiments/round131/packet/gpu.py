from launch import jobs
from pathlib import Path
import json,time,sys,subprocess
def batch(rows):
    pending={k:c for k,c in rows.items() if not Path(k+'.txt').exists()}
    if not pending:return
    mem=max(round(c['m']**2*c['n']*74/2**20)+2500 for c in pending.values())
    cmd="""set -eu
export CUDA_VISIBLE_DEVICES=3
nvidia-smi -i 3 --query-gpu=index,name,memory.free --format=csv >&2
test "$(nvidia-smi -i 3 --query-gpu=memory.free --format=csv,noheader,nounits)" -gt """+str(mem)+"""
d=$(mktemp -d /tmp/packet131.XXXXXXXX)
trap 'rm -rf "$d"' EXIT
cd "$d"
cat >sim.cu <<'SOURCE'
"""+Path('packet.cu').read_text()+"""
SOURCE
/usr/local/cuda/bin/nvcc -std=c++17 -O3 -arch=native sim.cu -o sim
"""
    for name,c in pending.items():
        assert not Path(name+'.part').exists() and name.replace('_','').replace('-','').isalnum()
        seq=[c['m'],c['n'],c['steps'],int(c['top']),int(c['axis']=='X'),c['gamma'],c['amp'],c['q'],c['speed'],c['width'],*c['prev'],*[x for v in c['cell'] for x in v]]
        cmd+="echo BEGIN "+name+"\n./sim <<'DATA'\n"+' '.join(map(str,seq))+"\nDATA\necho END "+name+"\n"
        Path(name+'.json').write_text(json.dumps(c,indent=1)+'\n')
    start=time.monotonic()
    with subprocess.Popen(['ssh','-T','cloudml','bash -s'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as proc:
        proc.stdin.write(cmd);proc.stdin.close()
        f=None
        for line in proc.stdout:
            x=line.split()
            if x[0]=='BEGIN':
                p=Path(x[1]+'.part');f=p.open('x')
            elif x[0]=='END':
                f.close();p.rename(p.with_suffix('.txt'));f=None
                print(x[1],'done',round(time.monotonic()-start,1),flush=True)
            else:
                f.write(line)
                if x[0]=='STOP' or x[0]=='D' and int(x[1])%256==0:
                    f.flush();print(p,x[1],round(time.monotonic()-start,1),x[-2:],flush=True)
        if proc.wait():raise RuntimeError('CUDA run failed')
if __name__=='__main__':
    subprocess.run(['shasum','-a','256','-c','protocol.sha256'],check=True)
    for i in map(int,sys.argv[1:]):batch(jobs(i))
