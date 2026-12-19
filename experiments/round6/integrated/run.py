from pathlib import Path
import json,tempfile,subprocess
with tempfile.TemporaryDirectory() as t:
    exe=t+'/test'
    subprocess.run(['c++','-O3','-std=c++17','model.cpp','-o',exe],check=True)
    txt=subprocess.check_output([exe],text=True)
print(txt)
r=[dict(zip('R amplitude energy max_drift clock ray peak_curvature W Y alt'.split(),map(float,s.split()))) for s in txt.splitlines()]
assert len(r)==15
Path('results.json').write_text(json.dumps(r,indent=2)+'\n')
for i in range(3):
    fine=r[12+i]
    assert abs(fine['W']-fine['ray'])<.001
    assert abs(fine['Y']-fine['ray'])<.011
    assert fine['max_drift']<4e-7
    assert abs(fine['W']-fine['alt'])>(.1 if i else -1)
assert r[12]['W']==r[12]['alt']
