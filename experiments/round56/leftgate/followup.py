from pathlib import Path
import sys,json,hashlib
from run import group,load
from gpu import launch,pairs,cell
def configs():
    for axis in (0,3):
        for a,b in pairs:
            if axis==0 or a==1:yield axis,a,b,10,*cell()
if __name__=='__main__':
    assert hashlib.sha256(Path('followup.md').read_bytes()).hexdigest()==Path('followup.sha256').read_text().split()[0]
    if '--launch' in sys.argv:launch('midpoint.txt',configs())
    D=load('midpoint.txt')
    assert set(D)=={cfg[:4] for cfg in configs()}
    out=[group(D,axis,10) for axis in (0,3)]
    Path('midpoint.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
