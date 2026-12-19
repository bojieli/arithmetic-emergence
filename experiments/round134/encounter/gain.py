import run as m
from run import *
jobs=[(8,1,a,b,1,1,g,40,.15) for g in [.01,.1,-.1,.25]for a in range(-1,5)for b in range(-1,5)]
with tempfile.TemporaryDirectory()as t:
 m.exe=t+'/test';build(m.exe)
 with ThreadPoolExecutor(4)as pool:res=list(pool.map(m.calc,jobs))
Path('gain.json').write_text(json.dumps(res))
