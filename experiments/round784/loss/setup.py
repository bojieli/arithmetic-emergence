from pathlib import Path
import numpy as np
z=Path('../../round778/relax/Z.bin').read_bytes()
w=Path('../../round657/leak/weak_0.bin').read_bytes()
assert z[:2500]==w[:2500] and len(z)+40==len(w)
x=np.frombuffer(z[2500:],'d').reshape(2,125,801)
assert np.max(abs(x.mean(axis=1)))<1e-12 and not x[:,:,135:].any()
Path('zero.bin').write_bytes(w[:2540]+z[2500:])
