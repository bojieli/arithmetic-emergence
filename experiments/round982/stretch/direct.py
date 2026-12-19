from pathlib import Path
import subprocess,sys
if sys.argv[1]=='build':
    src=Path('../../round858/memory/nonlinear.cpp').read_text().replace('#include "foldbase.cpp"','#include "../../round858/memory/foldbase.cpp"').replace('n%lround(1./dt)','n%lround(.2/dt)')
    Path('direct.cpp').write_text(src)
    subprocess.run(['clang++','-std=c++17','-mcpu=native','-O3','-ffast-math','-Wno-return-type','direct.cpp','-o','direct'],check=True)
else:
    src=Path('run.py').read_text().replace('../../round858/memory/nonlinear','./direct').replace('states_{scale}', 'direct_{scale}')
    exec(src)
