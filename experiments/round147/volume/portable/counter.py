from design import *
from tempfile import TemporaryDirectory
import subprocess
with TemporaryDirectory() as td:
    exe=td+'/test'
    subprocess.run(['c++','-std=c++17','-O3','counter.cpp','-o',exe],check=True)
    for j in (7,8):
        for k,c in jobs(j).items():
            if c['gamma']!=.032 and (j!=7 or c['gamma']):continue
            out=subprocess.check_output([exe],input=' '.join(map(str,sequence(c)))+'\n',text=True)
            Path(k+'.real').write_text(out)
            print(k,out.splitlines()[-1],flush=True)
