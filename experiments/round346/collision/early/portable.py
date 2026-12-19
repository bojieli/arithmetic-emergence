"""Package selected records and validate the reduced results on the scoring host."""
from pathlib import Path
import math,hashlib,gzip,json,subprocess,sys,shutil,struct
root=Path('portable')
here=root/'early';here.mkdir(parents=True,exist_ok=True)
(root/'coast').mkdir(exist_ok=True)
for path in ('../score.py','../coast/score.py','../coast/interpolate.py','odd.py','protocol.md','odd.md'):
    shutil.copy(path,here/path)
t=Path('evaluate.py').read_text()
replacement="""with gzip.open(n+'.gz','rb')as f:
        full=bytearray(221*32*m)
        for i,z in enumerate(rows):
            j=math.floor(z[10]/(.2/d))
            if 150<=i<=185:
                full[i*32*m:(i+1)*32*m]=f.read(32*m)
            else:
                for a in range(2):
                    for k in range(j-5,j+7):
                        start=16*((i*2+a)*m+k%m)
                        full[start:start+16]=f.read(16)
        assert f.read()==b''
    b=bytes(full)"""
t=t.replace("b=Path(n+'.bin').read_bytes()",replacement).replace("Path(n+'.bin').read_bytes()==Path(f+'.bin').read_bytes()","Path(n+'.gz').read_bytes()==Path(f+'.gz').read_bytes()")
(here/'evaluate.py').write_text('import gzip\n'+t)
for p in sorted(Path().glob('d2L40*.txt')):
    n=p.stem;shutil.copy(p,here/p)
    b=Path(n+'.bin').read_bytes();m=400
    rows=[list(map(float,x.split()[2:]))for x in p.read_text().splitlines()]
    raw=bytearray()
    for i,z in enumerate(rows):
        j=math.floor(z[10]/.1)
        if 150<=i<=185:
            raw.extend(b[i*32*m:(i+1)*32*m])
        else:
            for a in range(2):
                for k in range(j-5,j+7):
                    start=16*((i*2+a)*m+k%m)
                    raw.extend(b[start:start+16])
    (here/(n+'.gz')).write_bytes(gzip.compress(raw,compresslevel=3,mtime=0))
(root/'replay.sh').write_text('''#!/bin/sh
set -eu
python3 check.py
cd early
python3 evaluate.py
python3 odd.py
''')
(root/'check.py').write_text('''from pathlib import Path
import hashlib
for line in Path('archive.sha256').read_text().splitlines():
    sha,name=line.split()
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==sha
''')
(root/'README.md').write_text('''# Ordinary impact, earlier sheet

Run `sh replay.sh` in this directory with standard Python 3. This includes every d2 L40 trial from the earlier-sheet protocol. The compressed files retain the full periodic axial tile and point observations during the coast, plus the measured interpolation stencils covering stationary registration outside the interval. Unused values there are zero-filled. No mechanical velocity model enters the detector. The unprojected three-dimensional centroids, neutral norm and ball fractions come from the recorded simulations. Replaying these reductions from lattice fields requires the full original study.

Each record uses a suffix p1 for the positive pulse and n1 for the opposite sign. The ordinary charged launch is identical for all records. See early/protocol.md and early/odd.md. No clock timing is inferred from pulse-off or zero-feedback data. Readouts use a charged harmonic at either the central transverse site or its neighboring 5×5 tile.
''')
files=sorted(p for p in root.rglob('*')if p.is_file()and p.suffix in ('.gz','.py','.txt','.sh','.md'))
(root/'archive.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(root))+'\n'for p in files))
subprocess.run(['sh','replay.sh'],cwd=root,check=True)
for k in ('results','pairs','odd'):
    a=json.loads((here/(k+'.json')).read_text())
    b=json.loads(Path(k+'.json').read_text())
    assert a=={n:z for n,z in b.items()if n.startswith('d2L40')}
print('Verified',sum(p.stat().st_size for p in files))
