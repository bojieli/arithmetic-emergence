import numpy as np
from pathlib import Path
w=Path('W.bin').read_bytes();W=np.frombuffer(w[2500:]).reshape(2,125,801)
Z=np.fromfile('Z.bin',offset=2500).reshape(2,125,801)
M=W.mean(axis=1,keepdims=True)
for tag,X in [('N',W-M),('B',Z+M)]:
    Path(tag+'.bin').write_bytes(w[:2500]+X.tobytes())
print('relative change due to taper',np.linalg.norm((Z-W+M).reshape(2,-1),axis=1)/np.linalg.norm((W-M).reshape(2,-1),axis=1))
