import subprocess,sys,tempfile,shutil
from pathlib import Path
import concurrent.futures
root=Path(__file__).resolve().parent
def check(name):
    with tempfile.TemporaryDirectory() as d:
        for s in {name,'modes'}:
            (Path(d)/s).mkdir()
            shutil.copy(root/s/'run.py',Path(d)/s/'run.py')
        dest=Path(d)/name
        subprocess.run([sys.executable,'run.py'],cwd=dest,stdout=subprocess.DEVNULL,check=True)
        assert (dest/'results.json').read_bytes()==(root/name/'results.json').read_bytes()
        return name+' identical'
with concurrent.futures.ThreadPoolExecutor(4) as pool:
    for row in pool.map(check,'coherence dispersion inverse modes orbits single'.split()):print(row)
