from pathlib import Path
import json,subprocess,sys,time
candidates=json.loads(Path('reference.json').read_text())
def config(i,g,volume,steps,amplitude=None):
    c=dict(candidates[i])
    c.update(gamma=g,steps=steps)
    if volume==1:c.update(m=540,n=1360)
    if volume==2:c.update(m=320,n=640)
    if amplitude!=None:c.update(amp=amplitude)
    return c
def launch(configs):
    need=round(max(c['m']**2*c['n']*232/2**20 for c in configs.values())+4000)
    cmd="""set -eu
export CUDA_VISIBLE_DEVICES=3
nvidia-smi -i 3 --query-gpu=index,name,memory.free --format=csv >&2
test "$(nvidia-smi -i 3 --query-gpu=memory.free --format=csv,noheader,nounits)" -gt 20000
d=$(mktemp -d /tmp/spatial113.XXXXXXXX)
trap 'rm -rf "$d"' EXIT
cd "$d"
cat >sim.cu <<'SOURCE'
"""+Path('spatial.cu').read_text()+"""
SOURCE
/usr/local/cuda/bin/nvcc -std=c++17 -O3 -arch=native sim.cu -o sim
./sim <<'INPUT'
"""
    for row,(name,c) in enumerate(configs.items()):
        if Path(name+'.txt').exists() or Path(name+'.part').exists():raise ValueError(name)
        cmd+=' '.join(map(str,[row,c['gamma'],c['filter'],c['m'],c['n'],c['steps'],c['r'],c['width'],c['q'],c['amp'],c['speed'],c['frequency'],*c['previous'],*c['cell']]))+'\n'
    cmd+='INPUT\n'
    cmd=cmd.replace(" -gt 20000"," -gt "+str(need))
    tmp={j:Path(k+'.part') for j,k in enumerate(configs)}
    for name,c in configs.items():Path(name+'.json').write_text(json.dumps(c,indent=1)+'\n')
    t0=time.monotonic()
    with subprocess.Popen(['ssh','-T','cloudml','bash -s'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as proc:
        proc.stdin.write(cmd);proc.stdin.close()
        for line in proc.stdout:
            x=line.rstrip().split();i,t=map(int,x[1:3] if x[0]=='failed' else x[:2])
            with tmp[i].open('a') as f:f.write(line)
            if t%128==0 or x[0]=='failed' or float(x[-3])>1.e6:print(tmp[i],t,round(time.monotonic()-t0,1),x[-3],flush=True)
        if proc.wait():raise RuntimeError('CUDA failed')
    for j,p in tmp.items():p.rename(p.with_suffix('.txt'))
from design import design,lam
def jobs():
    rows={}
    for mode,amp in (('strong',70),('weak',.2),('low',.2)):
        for g,operator in [(0,1),(1,1),(-1,1) if amp==70 else (1,0)]:
            c=config(0,.001*g,2,400,amp)
            if mode=='low':
                c.update(design(1,.16))
                c.update(top=False,eigen=c['base']+lam(.16))
                c.pop('predicted');c.pop('curvature')
            c.update(filter=operator)
            rows[f'{mode}_{g}_{operator}']=c
    return rows
if __name__=='__main__':
    subprocess.run(['shasum','-a','256','-c','protocol.sha256'],check=True)
    for name,c in jobs().items():
        if not Path(name+'.txt').exists():launch({name:c})
