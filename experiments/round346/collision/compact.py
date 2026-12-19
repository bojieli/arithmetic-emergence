"""Archive every centroid and sphere score and enough raw profile samples to repeat overlap."""
import gzip,hashlib,json,shutil,struct,sys
from pathlib import Path
def make(root,which):
    destination=root/'portable'
    destination.mkdir(exist_ok=True)
    lo=150 if which else 100
    start=Path('score.py').read_text()
    if which:
        extra=(root/'score.py').read_text()
        start=start[:start.index('def measure')].replace('len(z)==48','len(z)==50').replace('idx=20','idx=70')+extra[extra.index('def measure('):]
    start=start.replace("lines=Path(n+'.txt').read_text().splitlines()","lines=records[n].splitlines()")
    start=start.replace("memoryview(Path(n+'.bin').read_bytes()).cast('d')","memoryview(gzip.decompress(Path(n+'.gz').read_bytes())).cast('d')")
    start=start.replace('len(b)==221*m*2',f'len(b)=={186-lo}*m*2')
    start=start.replace('k=2*(m*t+i%m)',f'k=2*(m*(t-{lo})+i%m)')
    start=start.replace("for p in sorted(Path().glob('d*L*g*a*.txt')):","for p in sorted(Path().glob('d*L*g*a*.gz')):").replace("for p in sorted(Path().glob('d*L*g*a*.txt')):","for p in sorted(Path().glob('d*L*g*a*.gz')):")
    start=start.replace("if not Path(f+'.txt').exists():","if f not in records:")
    (destination/'score.py').write_text('''import gzip,json,hashlib
from pathlib import Path
for line in Path('archive.sha256').read_text().splitlines():
    h,p=line.split()
    assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
records=json.loads(gzip.decompress(Path('trajectories.gz').read_bytes()))
'''+start)
    selected={}
    for p in root.glob('d*L*g*a*.txt'):
        if not p.name.startswith('d2L40'):continue
        rec=p.read_text()
        raw=p.with_suffix('.bin').read_bytes()
        assert len(raw)==221*6400
        (destination/(p.stem+'.gz')).write_bytes(gzip.compress(raw[lo*6400:186*6400],compresslevel=3,mtime=0))
        selected[p.stem]=rec
    (destination/'trajectories.gz').write_bytes(gzip.compress(json.dumps(selected).encode(),compresslevel=3,mtime=0))
    for k in ['protocol.md']if which else ['plan.md','report.md']:shutil.copy(root/k,destination/k)
    files=sorted(p for p in destination.iterdir()if p.suffix in ('.py','.gz','.md')and p.name!='README.md')
    (destination/'archive.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n'for p in files))
    (destination/'README.md').write_text('''# Offline collision measurements at d2 L40

Run `python3 score.py` with the Python standard library. All 221 trajectory observations are stored, along with the full periodic axial lines for every sample required by the overlap and phase comparisons. The replay recomputes the axial profile interpolation, distortion test and clock estimates, using the precomputed three-dimensional charge-center moments and enclosure sums. It does not integrate the field equations.
''')
    import subprocess
    subprocess.run([sys.executable,'score.py'],cwd=destination,check=True,stdout=subprocess.DEVNULL)
    for k in ['results.json','pairs.json']if which else ['results.json']:
        q=json.loads((destination/k).read_text());r=json.loads((root/k).read_text())
        assert q=={n:v for n,v in r.items()if n in selected}
    print(root,len(selected),sum(p.stat().st_size for p in destination.iterdir()if p.is_file()))
if __name__=='__main__':
    if 'coast'in sys.argv:make(Path('coast'),True)
    else:make(Path('.'),False)
