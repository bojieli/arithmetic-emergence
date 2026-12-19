from tempfile import TemporaryDirectory
from pathlib import Path
import subprocess
with TemporaryDirectory() as d:
    cmd=str(Path(d)/'predict')
    subprocess.run(['c++','-std=c++17','-O3','predict.cpp','-o',cmd],check=True)
    result=subprocess.run([cmd],input=Path('inputs.txt').read_bytes(),stdout=subprocess.PIPE,check=True)
    Path('predictions.txt').write_bytes(result.stdout)
