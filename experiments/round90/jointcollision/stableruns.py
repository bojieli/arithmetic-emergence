from stablecases import stable
from gpu import launch
from pathlib import Path
import subprocess
if __name__=='__main__':
    subprocess.run(['shasum','-a','256','-c','stable.sha256'],check=True)
    for m in (100,120,400):
        p=Path(f'box{m}.cu')
        p.write_text(f'#define BOX {m}\n'+Path('stable.cu').read_text())
        try:
            launch(p,[(f's{i}.bin',' '.join(map(str,r)),(4*m+36*9)*5*r[0]*8) for i,r in enumerate(stable()) if r[5]==m])
        finally:p.unlink()
