import subprocess,sys,tempfile,shutil
from pathlib import Path
import concurrent.futures
root=Path(__file__).resolve().parent
def check(name):
    with tempfile.TemporaryDirectory() as d:
        if name=='phase':
            base=Path(d)
            d=base/name
            d.mkdir()
            (base/'gravity').mkdir()
            shutil.copy(root/'gravity'/'run.py',base/'gravity')
        for f in (root/name).iterdir():
            if f.suffix in ('.py','.cpp'):shutil.copy(f,d)
        subprocess.run([sys.executable,'run.py'],cwd=d,stdout=subprocess.DEVNULL,check=True)
        assert (Path(d)/'results.json').read_bytes()==(root/name/'results.json').read_bytes()
        return name+' identical'
with concurrent.futures.ThreadPoolExecutor(4) as pool:
    for row in pool.map(check,'core dimension distance echo gravity packet speed phase'.split()):print(row)
