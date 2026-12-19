import subprocess,sys
from pathlib import Path
folder=sys.argv[1]
assert folder in ['blind209.28fdo4eC','blind209.xjGyHCcz']
for name in ['records.txt','aperture.bin']:
    cmd=f"cd /tmp/arith306/clock/{folder} && exec 4<{name} && sleep 55 && cat <&4"
    out=Path(folder+'.'+name)
    globals()[name]=subprocess.Popen(['ssh','-T','cloudml2',cmd],stdout=out.open('wb'))
for name in ['records.txt','aperture.bin']:print(name,globals()[name].wait())
