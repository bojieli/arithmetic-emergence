from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
with TemporaryDirectory() as d:
    cmd=str(Path(d)/'predict')
    subprocess.run(['c++','-O3','-std=c++17','predictor.cpp','-o',cmd],check=True)
    out=subprocess.run([cmd],input=Path('inputs.txt').read_bytes(),stdout=subprocess.PIPE,check=True)
    Path('forecast.txt').write_bytes(out.stdout)
