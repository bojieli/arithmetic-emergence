from pathlib import Path
import subprocess,base64
src=base64.b64encode(Path('rng.cpp').read_bytes()).decode()
cmd='d=$(mktemp -d /dev/shm/ae1355.XXXXXX) && echo '+src+' | base64 -d | g++ -std=c++17 -O3 -x c++ - -o "$d/rng" && "$d/rng"'
raw=subprocess.check_output(['mier-connect','ssh','cloudml','--',cmd])
assert len(raw.splitlines())==588
Path('seeds.txt').write_bytes(raw)
