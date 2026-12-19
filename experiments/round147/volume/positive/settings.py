import sys
from pathlib import Path
sys.path.insert(0,str(Path('..').resolve()))
from design import *
def jobs(j):
    return {f'b{round(k*1000)}g{round(g*1000)}':config(2,120,k,g,24,32,True) for g in (0.,.001,.032) for k in ((0.,.125) if j==0 else (.20,))}
