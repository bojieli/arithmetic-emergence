import tempfile,subprocess as sp,sys,shutil
from pathlib import Path
with tempfile.TemporaryDirectory()as d:
 for name in ['decode.cpp','predict.cpp','tile.inc','fit.py']:shutil.copy('../../round202/orientation/'+name,d)
 shutil.copy('inputs.gz',d)
 Path(d,'blind.py').write_text(Path('../../round202/orientation/blind.py').read_text().replace('==3650','==625'))
 sp.run([sys.executable,'blind.py'],cwd=d,check=True)
 shutil.copy(d+'/predictions.json','.')
