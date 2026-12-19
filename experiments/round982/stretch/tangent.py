from pathlib import Path
import subprocess,sys
f=Path('../../round976/stationary')
if sys.argv[1]=='build':
    s=(f/'wave.cpp').read_text().replace('double t=n*dt,r=i*h;', 'double scale=atof(argv[6]); double t=155+(n*dt-155)/scale,r=i*h/scale;')
    Path('tangent.cpp').write_text(s)
    subprocess.run(['clang++','-std=c++17','-O3','-ffast-math','-mcpu=native','-Wno-return-type','tangent.cpp','-o','tangent'],check=True)
else:
    k=sys.argv[6]
    src=(f/'wave.py').read_text().replace("'./wave'","'./tangent'").replace('str(count)]','str(count),k]').replace("f'fields_","f's{k}_fields_")
    exec(src)
