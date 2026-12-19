from pathlib import Path
import subprocess
s=Path('gyro.cpp').read_text().replace('if(v>1e-12)','if(v>1e-8)')
Path('cut.cpp').write_text(s)
subprocess.run(['clang++','-std=c++17','-O3','-mcpu=native','cut.cpp','-o','cut'],check=True)
s=Path('gyrojobs.py').read_text().replace('./gyro','./cut').replace("f'g_","f'c_")
exec(s.split("if __name__")[0])
with ThreadPoolExecutor(2) as pool:list(pool.map(run,[(.5,4,4096),(.25,4,4096)]))
