import subprocess,tempfile
from pathlib import Path
with tempfile.TemporaryDirectory() as t:
 exe=t+'/grad'
 subprocess.run(['c++','-std=c++17','-O3','gradient.cpp','-o',exe],check=True)
 Path('gradient.log').write_bytes(subprocess.check_output([exe]))
