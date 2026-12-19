import subprocess,json,sys
from pathlib import Path
files={f:Path(f).read_text() for f in ('verify.py','interval.py','theory.py','model.py','cubic.py','coefficients.py')}
src='''from tempfile import TemporaryDirectory
from pathlib import Path
import os,sys,subprocess
files='''+repr(files)+'''
with TemporaryDirectory() as d:
    root=Path(d)
    for f,v in files.items():(root/f).write_text(v)
    subprocess.run([sys.executable,'verify.py'],cwd=d,stdout=sys.stderr,check=True)
    sys.stdout.write((root/'verified.json').read_text())
'''
a=subprocess.run(['ssh','-T','-o','BatchMode=yes','cloudml','CUDA_VISIBLE_DEVICES=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -'],input=src,stdout=subprocess.PIPE,text=True,check=True)
Path('verified.json').write_text(a.stdout)
