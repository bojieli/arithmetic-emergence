"""Build a self-contained subset of R81 paired observations."""
from pathlib import Path
from itertools import product
with Path('baseline.bin').open('wb') as f:
    for q in (0,1,2):
        d=Path('../../round81/twist/p%d_0.bin'%q).read_bytes()
        assert len(d)==16*256*61*2*8
        f.write(d[:4*256*61*2*8])
