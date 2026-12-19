from run import *
from pathlib import Path
import itertools
with tempfile.TemporaryDirectory()as tmp:
    trace=Path(tmp)/'trace'
    sp.run(['c++','-std=c++17','-O3','trace.cpp','-o',trace],check=True)
    basis=sp.check_output([sys.executable,'basis.py','120','24','--strict'])
    raw=sp.check_output([trace,'24','120','.20','.90','4','.30','.65'],input=basis,text=False)
    Path('tracking.tsv').write_bytes(raw)
