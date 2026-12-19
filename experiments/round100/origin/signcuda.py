"""Validate signed contact background on all primary cases, using the identical solver."""
from pathlib import Path
from gpu import launch
from cases import cases
from array import array
from tempfile import TemporaryDirectory
import subprocess
def source(m):
    src=Path('origin.cu').read_text()
    start='v[C-2]=fmin(v[C-2],fabs(S));v[C-1]=fmax(v[C-1],fabs(S));'
    # All contact y are odd, so checker sign is −(−1)^(x+w).
    repl='double v0=((w+j/4)%2?S:-S);v[C-2]=fmin(v[C-2],v0);v[C-1]=fmax(v[C-1],v0);'
    assert start in src
    return f'#define BOX {m}\n'+src.replace(start,repl)
if __name__=='__main__':
    subprocess.run(['shasum','-a','256','-c','protocol.sha256'],check=True)
    ids=(0,1,2,*range(5,14))
    out=array('d')
    with TemporaryDirectory(dir='.') as d:
        for m in (100,120,400):
            p=Path(d)/'sim.cu'
            p.write_text(source(m))
            jobs=[]
            for i in ids:
                r=cases()[i]
                if r[0]==m:jobs.append((str(Path(d)/f'z{i}.bin'),' '.join(map(str,r)),36*18*5*r[1]*8))
            launch(p,jobs)
        for i in ids:
            x=array('d',(Path(d)/f'z{i}.bin').read_bytes())
            out.extend([min(x[16::18]),max(x[17::18])])
    Path('signs.bin').write_bytes(out.tobytes())
