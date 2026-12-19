import sys
from pathlib import Path
sys.path.insert(0,'../../round1063/compact')
from fetch import *
def lookup(f,j):
 path=Path(str(f)+'.centers.npy')
 if path.exists():return np.load(path)[j]
 return center(np.load(str(f)+'.vol.npy',mmap_mode='r'),[28,36,42][j],2)
import re
code=Path(sys.argv[1]).read_text()
code,n=re.subn(r"center\(np.load\((base|str\(f\))\+'\.vol\.npy'(?:,mmap_mode='r')?\),\[28,36,42\]\[j\],2\)",r'lookup(\1,j)',code)
assert n
sys.argv=sys.argv[1:]
__file__=sys.argv[0]
exec(compile(code,__file__,'exec'))
