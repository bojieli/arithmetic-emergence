from pathlib import Path
import numpy as np
raw=[]
for i in range(5):
 a=np.load(f'data/dev{i}.npz'); b=np.load(f'../../round563/compact/data/b_260_{i}_blind_2_0.05_1100.npz')
 print(i,max(abs(a['phi']-b['phi'])),max(abs(a['x']-b['x'])),max(abs(a['m0_64_1']-b['m0_64_1']).ravel()))
 assert max(abs(a['phi']-b['phi']))<1e-8
 raw.append(np.load(f'data/spatial_dev{i}.npz')['raw'])
raw=np.stack(raw,axis=-1)
assert raw.shape==(481,4,5) and np.isfinite(raw).all()
np.savez('dev.npz',raw=raw)
print(raw.mean((0,2)),raw.std((0,2)))
