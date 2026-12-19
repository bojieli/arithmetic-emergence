from pathlib import Path
import json, math, shutil, subprocess, sys, tempfile, textwrap
D=Path(__file__).resolve().parent
if not __debug__: raise RuntimeError('Enable assertions')
def compare(a,b):
    if isinstance(a,dict):return a.keys()==b.keys() and all(compare(a[k],b[k]) for k in a)
    if isinstance(a,list):return len(a)==len(b) and all(compare(x,y) for x,y in zip(a,b))
    if isinstance(a,float):return math.isclose(a,b,rel_tol=1e-7,abs_tol=1e-13)
    return a==b
with tempfile.TemporaryDirectory() as folder:
    w=Path(folder)
    for f in D.glob('*.py'):shutil.copy(f,w/f.name)
    for key in 'robust absorber redundancy certify spectral chirp scores bounds grid distortion chain'.split():
        subprocess.run([sys.executable,key+'.py'],cwd=w,stdout=subprocess.DEVNULL,check=True)
        f=key+'.json'
        assert compare(json.loads((w/f).read_text()),json.loads((D/f).read_text())),key
        print('PASS',key,flush=True)
    for name,src in [('cyclotomic',(D/'coverage.md').read_text().split('~~~python')[1].split('~~~')[0]),
                     ('reverse','    import json, math'+(D/'refinement.md').read_text().split('    import json, math')[1])]:
        subprocess.run([sys.executable,'-c',textwrap.dedent(src)],cwd=w,check=True)
        print('PASS',name)
