import sys
sys.path.pop(0)
from pathlib import Path
import subprocess,concurrent.futures
src=Path('../../round1163/launch/cycle.cpp').read_text().replace('TEST(19);','TEST(19);TEST(31);TEST(51);TEST(101);')
Path('cpu.cpp').write_text(src)
subprocess.run(['clang++','-O3','-std=c++17','-ffp-contract=off','cpu.cpp','-o','cpu'],check=True)
def run(args):
 n,d=args
 out=subprocess.check_output(['./cpu',str(n),'0','1',str(2**(d//2)),'.025'],text=True)
 val=float(out.split()[5]);gpu=float(next(Path('results').glob(f'*/{n}_100_0.025_1.out')).read_text().splitlines()[d].split()[-1])
 print(n,d,val,gpu,abs(val/gpu-1),flush=True)
with concurrent.futures.ThreadPoolExecutor(3) as p:list(p.map(run,[(n,j) for n in [31,51,101] for j in [0,12,14]]))
