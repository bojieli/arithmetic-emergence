import pathlib,subprocess,sys,hashlib,shutil
root=pathlib.Path(__file__).resolve().parent
def hashes():
    return {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in root.glob('*/*') if p.suffix in ('.json','.csv')}
before=hashes()
for script in ('observables/ring.py','addition/pulses.py','composition/folds.py','optics/optics.py','crossings/model.py','crossings/fibres.py','theory/textures.py','theory/threshold.py'):
    p=root/script
    subprocess.run([sys.executable,p.name],cwd=p.parent,stdout=subprocess.DEVNULL,check=True)
    print('PASS',script)
if shutil.which('node'):subprocess.run(['node','check.cjs'],cwd=root/'crossings',check=True)
else: print('Node missing: JS cross-check skipped')
after=hashes()
print('Changed output files:',[f for f in after if before.get(f)!=after[f]])
