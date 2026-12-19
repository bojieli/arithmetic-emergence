from pathlib import Path
import tempfile,subprocess,sys,shutil,concurrent.futures
root=Path(__file__).resolve().parent
names="robust boost history lens load passive product read shape sparse universal feedback register".split()
def check(name):
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        for f in (root/name).iterdir():
            if f.name=='input.json' or f.suffix in ('.py','.cpp','.h'):shutil.copy(f,d)
        subprocess.run([sys.executable,'run.py'],cwd=d,check=True,stdout=subprocess.DEVNULL)
        assert (d/'results.json').read_bytes()==(root/name/'results.json').read_bytes(),name
        return name+' identical'
if __name__=='__main__':
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        for res in pool.map(check,sys.argv[1:] or names):print(res,flush=True)
