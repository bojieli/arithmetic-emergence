from pathlib import Path
import subprocess
p=Path('direct.part')
with p.open('xb') as f:subprocess.run(['./direct','4800','.125','3','0','0','1'],stdout=f,check=True)
assert p.stat().st_size==9601*383*8
p.rename('direct.bin')
