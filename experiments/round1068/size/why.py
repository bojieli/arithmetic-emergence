from pathlib import Path
import numpy as np
files=sorted(Path('.').glob('*_1.0_0.0625.txt'))
assert len(files)==7
for f in files:
 for row in f.read_text().splitlines():
    tag,w,r,*v=row.split()
    if r!='36':continue
    u=np.array(v,float)
    print(tag,w,*np.round(u,7))
