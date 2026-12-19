from pathlib import Path
import subprocess,tempfile,shutil,sys,concurrent.futures
root=Path(__file__).resolve().parent
names={11:"clocks interaction mobile observer scaling",12:"access clocks gravity internal mobile products spectral transverse",13:"balance constraint inertia rings shared cross refinement scale"}[int(root.name[5:])].split()
def check(name):
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)/name;d.mkdir();folder=root/name
        if name=='cross':
            target=d.parent/'round11'/'observer'
            target.mkdir(parents=True)
            shutil.copy(root.parent/'round11'/'observer'/'results.json',target)
            d=d.parent/'round13'/name
            d.mkdir(parents=True)
        if name in ('shared','scale'):
            (d.parent/'inertia').mkdir()
            shutil.copy(root/'inertia'/'results.json',d.parent/'inertia')
        for f in folder.iterdir():
            if f.suffix in ('.py','.cpp','.h'):shutil.copy(f,d)
        subprocess.run([sys.executable,'run.py'],cwd=d,check=True,stdout=subprocess.DEVNULL)
        assert (d/'results.json').read_bytes()==(folder/'results.json').read_bytes(),name
        return name+' identical'
if __name__=='__main__':
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        for res in pool.map(check,sys.argv[1:] or names):print(res,flush=True)
