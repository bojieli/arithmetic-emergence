"""Secondary controls without altering the primary source."""
from pathlib import Path
import json,hashlib,sys
import gpu
from run import read,summarize
def jobs(fixed):
    for kind in ((2,) if fixed else (0,1)):
        for axis in (0,1):
            for pair,rep in gpu.reps(kind):
                if pair==rep:
                    for d in ((5,10) if fixed else (5,)):
                        yield kind,axis,300,*rep,120,d,.35,.004,*gpu.harper()
def experiment(fixed,launch):
    source=Path('wave.cu').read_text()
    if fixed:
        source=source.replace('m.h=.2;', 'm.h=.25;').replace('m.c2=.04*','m.c2=.0625*')
        name='fixed'
    else:
        source=source.replace('r=m.flat?0:(k*x)%P;', 'r=0;')
        name='flat_dynamics'
    assert source!=Path('wave.cu').read_text()
    f=name+'.txt'
    if launch:gpu.launch(f,jobs(fixed),source)
    data=read(f,jobs(fixed))
    if not fixed:
        primary=read('samples.txt',gpu.configs())
        assert all(r==primary[key] for key,r in data.items() if key[0]==1)
    groups=summarize(data,.25 if fixed else .2)
    Path(name+'.json').write_text(json.dumps(groups,indent=1,allow_nan=False)+'\n')
if __name__=='__main__':
    assert hashlib.sha256(Path('mechanism.md').read_bytes()).hexdigest()==Path('mechanism.sha256').read_text().split()[0]
    for fixed in (True,False):experiment(fixed,'--launch' in sys.argv)
