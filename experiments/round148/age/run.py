from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,sys,tempfile
jobs=[('source',24,120,.40,.9,0),('wide',36,120,.40,.9,0),('box',36,180,.40,.9,0),
 ('narrow',24,120,.20,.9,0),('broad',24,120,.60,.9,0),('low',24,120,.40,.54,0),('high',24,120,.40,1.20,0),
 ('positive',24,120,.40,.9,1),('kg',24,120,.40,.9,2),('quadratic',24,120,.40,.9,3)]
with tempfile.TemporaryDirectory()as tmp:
    exe=Path(tmp)/'trace'
    subprocess.run(['c++','-O3','-std=c++17','tracker.cpp','-o',exe],check=True)
    bases={(M,L):subprocess.check_output([sys.executable,'basis.py',str(L),str(M),'--strict']) for M,L in [(24,120),(36,120),(36,180)]}
    def study(j):
        key,M,L,s,a,mode=j
        raw=subprocess.check_output([exe,*map(str,j[1:])],input=bases[M,L])
        assert len(raw.splitlines())==9*321
        Path(key+'.tsv').write_bytes(raw)
        print(key,flush=True)
    with ThreadPoolExecutor(3) as pool:list(pool.map(study,jobs))
