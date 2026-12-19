"""Secondary time grid with a single free step after the controlled segment."""
from pathlib import Path
import sys,json,math,hashlib
from run import load,group
from gpu import launch,cell,pairs
def configs():
    for rate,axis in ((70,0),(350,0),(350,3)):
        for a,b in pairs:
            if (axis==0 and rate==350) or a==1 or (a,b)==(-2,-2) and rate==70:
                yield axis,a,b,rate,*cell()
def source():
    s=Path('wave.cu').read_text()
    s=s.replace('rate>1?rate:1','rate>1?15:1')
    s=s.replace('for(int s=0;s<frames;s++){','for(int s=0;s<frames;s++){\n          double h=frames==1?m.dt:s<14?m.dt/rate:m.dt*(1-14./rate);')
    s=s.replace('dz,m.dt/frames','dz,h')
    assert 'm.dt/frames' not in s and s.count('dz,h)')==2
    return s
if __name__=='__main__':
    assert hashlib.sha256(Path('faster.md').read_bytes()).hexdigest()==Path('faster.sha256').read_text().split()[0]
    if '--launch' in sys.argv:launch('fast.txt',configs(),source())
    data=load('fast.txt')
    assert set(data)=={cfg[:4] for cfg in configs()}
    out=[group(data,j,r) for r,j in ((70,0),(350,0),(350,3))]
    primary=group(load('samples.txt'),0,70)
    diff=max(math.dist(u['obs'],v['obs']) for u,v in zip(primary['trials'],out[0]['trials']))
    Path('fast.json').write_text(json.dumps(dict(groups=out,peak_70_channel_difference=diff),indent=1,allow_nan=False)+'\n')
