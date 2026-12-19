import sys
sys.path.insert(0,'../../round134/clock')
import run as clock
from run import *
base=json.loads((root/'results.json').read_text())
clock.pilot={(t['d'],t['R'],t['shape']):(t['p'],t['pilot']) for t in base if t['gamma']<0}
with tempfile.TemporaryDirectory() as temp:
 clock.exe=Path(temp)/'wave'
 subprocess.run(['c++','-std=c++17','-O3',root/'wave.cpp','-o',clock.exe],check=True)
 with ThreadPoolExecutor(3) as pool:
  data=list(pool.map(run,[(d,64,0,g,144,a,1)for d in [4,8]for a in [.1,.25]for g in [0,.001,.25]]))
for z in data:show(z)
Path('results.json').write_text(json.dumps(data,indent=1))
