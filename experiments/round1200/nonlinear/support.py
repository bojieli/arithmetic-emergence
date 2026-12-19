from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from itertools import product
import subprocess
s=Path('solve.cpp').read_text().replace('l/sqrt(N*1.)','l/10.').replace('double energy=0','double beyond=0,field=0;double energy=0').replace('energy+=Et;', '''if(fabs(pos)>sqrt(B)+.005+31*h/S){beyond+=Et;field+=E;}
     energy+=Et;''').replace('%.6g\\n','%.6g %.12g %.12g\\n').replace('tail/energy);','tail/energy,beyond/energy,field/gvel);')
assert 'beyond/energy' in s
Path('compact.cpp').write_text(s)
subprocess.run(['clang++','-O3','-std=c++17','compact.cpp','-o','compact'],check=True)
jobs=list(product([4096,8192],[2,4],[.5,.8],[0,.001,.02,.1]))+list(product([8192],[8],[.5,.8],[0,.001,.02,.1]))
def run(j):
 return subprocess.check_output(['./compact',*map(str,j)],text=True).strip()
with ThreadPoolExecutor(5) as pool:
 for line in pool.map(run,jobs):print(line,flush=True)
