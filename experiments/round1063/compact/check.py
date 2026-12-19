import sys
from pathlib import Path
sys.path.insert(0,'../../round1063/compact')
from fetch import *
def lookup(f,j):
 path=Path(str(f)+'.centers.npy')
 if path.exists():return np.load(path)[j]
 return center(np.load(str(f)+'.vol.npy',mmap_mode='r'),[28,36,42][j],2)
code=Path('evaluate.py').read_text().split("if __name__")[0]
key="center(np.load(str(f)+'.vol.npy',mmap_mode='r'),[28,36,42][j],2)"
assert code.count(key)==1
exec(code.replace(key,'lookup(f,j)'))
for j in [1,0,2]:
 for vol in [False,True]:
  a=run('../../round990/offset',j=j,vol=vol)
  b=run('.',j=j,vol=vol)
  print('difference',b-a,'stable rates and residuals',abs((b-a)[0,2:])<2,'signed residuals',b[1,4:]+b[0,4:],b[1,4:]-b[0,4:])
  if '1025' in str(Path.cwd()) and j==1 and not vol:
   print('fine axial minus half dt',run('../../round985/finewalk',h='.02')-b)
