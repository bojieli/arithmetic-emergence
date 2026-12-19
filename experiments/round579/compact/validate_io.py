from pathlib import Path
import os,subprocess,tempfile,numpy as np,zipfile
# No new data. Check that the measurement pipeline removes the hidden-distance metadata.
src=Path('redact.py').resolve()
q=np.load('../../round563/compact/blind.npz')['raw']
with tempfile.TemporaryDirectory() as d:
 for i in range(5):np.savez_compressed(Path(d)/f'spatial_case{i}.npz',raw=q[...,i],unused='arbitrary label')
 import sys
 subprocess.check_call([sys.executable,str(src)],cwd=d)
 p=Path(d)/'blind.npz'
 with zipfile.ZipFile(p) as z:
    info=z.infolist()[0]
    assert info.date_time==(1980,1,1,0,0,0) and info.compress_type==0 and not info.extra and not info.comment and not z.comment
    assert z.namelist()==['raw.npy']
    print('bytes',len(z.read('raw.npy')))
    assert len(z.read('raw.npy'))==681*2*2*5*8+128
 assert np.array_equal(np.load(p)['raw'],q)
 print('ok')
