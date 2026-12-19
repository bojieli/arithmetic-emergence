from score import *
import gzip,shutil
for f in Path('data').glob('*.txt'):
    d=read(f)
    np.savez_compressed(f.with_suffix('.npz'),y=d)
