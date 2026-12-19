from pathlib import Path
import numpy as np
def open_bank(path):
    # The original cluster npy header contains non-literal np.int64(561).
    # Accept only the exact documented representation and validate the byte count.
    p=Path(path)
    with p.open('rb') as f:
        header=f.read(128)
    if b'np.int64(561)' in header:
        assert header[:10]==b'\x93NUMPY\x01\x00v\x00'
        assert header[10:].strip()==b"{'descr': '<f4', 'fortran_order': False, 'shape': (241, 125, np.int64(561)), }"
        assert p.stat().st_size==128+241*125*561*4
        return np.memmap(p,dtype='<f4',mode='r',offset=128,shape=(241,125,561))
    return np.load(p,mmap_mode='r')
