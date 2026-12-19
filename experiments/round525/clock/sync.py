import subprocess
from pathlib import Path
root='cd /public-tools/r525; '
allfiles=subprocess.check_output(['ssh','cloudml3',root+'ls data/*.npz']).decode().split()
missing=[f for f in allfiles if not Path(f).exists()]
if missing:
    p=subprocess.Popen(['ssh','cloudml3',root+'tar cf - '+' '.join(missing)],stdout=subprocess.PIPE)
    subprocess.run(['tar','xf','-'],stdin=p.stdout,check=True)
    assert p.wait()==0
