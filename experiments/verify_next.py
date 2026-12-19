from pathlib import Path
import tempfile,hashlib,subprocess,sys,os
root=Path(__file__).resolve().parent
os.chdir(root)
def snapshot():
    return {str(p):hashlib.sha256(p.read_bytes()).hexdigest() for base in ['pump','next'] for p in Path(base).rglob('*') if p.suffix in ('.json','.csv')}
old=snapshot()
for name in ['pump/run','pump/composition','pump/readout','pump/check','next/audit/audit','next/audit/grids','next/static/run','next/area/area','next/dual/dual','next/dual/offsets','next/transport/check','next/noise/test','next/thermal/walk','next/memory/decoder','next/shears/shears']:
    p=Path(name+'.py')
    if name=='next/transport/check':
        with tempfile.TemporaryDirectory() as tmp:
            exe=Path(tmp)/'wave'
            subprocess.run(['clang++','-std=c++17','-O3',str(p.parent/'wave.cpp'),'-o',str(exe)],check=True)
            r=subprocess.check_output([exe])
            (p.parent/'wave.csv').write_bytes(r)
    subprocess.run([sys.executable,'-B',p.name],cwd=p.parent,check=True,stdout=subprocess.DEVNULL)
    print('PASS',p,flush=True)
new=snapshot()
print(len(new),'data files. Different hashes (platform floating-point/RNG may differ):',[k for k in new if new[k]!=old.get(k)])
