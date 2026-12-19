import subprocess as s,tempfile,json
from pathlib import Path
with tempfile.TemporaryDirectory() as d:
    exe=d+'/run'
    s.run(['c++','-std=c++17','-O3','main.cpp','-o',exe],check=True)
    raw=s.check_output([exe],text=True)
print(raw)
out=[dict(zip('radius amplitude substeps sites H0 drift minimum_core final_core central_density outside'.split(),map(float,x.split()))) for x in raw.splitlines()]
Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
