"""CPU replay, small stationary pilot. Scalar fixed-point solve, unlike CUDA Newton."""
import subprocess,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
def check():
    with tempfile.TemporaryDirectory() as td:
        exe=Path(td)/'cpu'
        subprocess.run(['c++','-O3','-std=c++17',str(root/'cpu.cpp'),'-o',exe],check=True)
        actual=[list(map(float,x.split())) for x in subprocess.check_output([exe],text=True).splitlines()]
    pilot=[[float(x.split()[i]) for i in (10,11,18,19,21)] for x in (root/'pilot_history.txt').read_text().splitlines()]
    assert len(actual)==len(pilot)==11
    diffs=[max(abs(x[i]-y[i]) for x,y in zip(actual,pilot)) for i in range(5)]
    assert max(diffs)<1e-8
    return diffs
if __name__=='__main__':print(check())
