from pathlib import Path
import sys
rdir=Path('../../round858/memory')
src=(rdir/'long.py').read_text().replace('T*.58+margin+140','T*1.16+225')
exec(src.split('raw=')[0])
exec('x,y='+(rdir/'fold.py').read_text().split('x,y=')[1].split("code='raw=")[0])
raw=subprocess.check_output(['./moments',str(L),*map(str,[h,dt,T])],input=idx.astype('i').tobytes()+f.tobytes()+np.bincount(cl).astype('i').tobytes())
Path(f'{tag}_{h}_{dt}_{T}.txt').write_bytes(raw)
