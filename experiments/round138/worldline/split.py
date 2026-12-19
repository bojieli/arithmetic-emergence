import run,subprocess,json,tempfile
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'split'
    subprocess.run(['c++','-std=c++17','-O3','-Wno-return-type','split.cpp','-o',exe],check=True)
    r=json.load(open('inputs.json'))[0]
    raw=subprocess.check_output([exe,*map(str,r['p'])],text=True)
z=list(zip(*[list(map(float,ln.split())) for ln in raw.splitlines()]))
orig=json.load(open('reference.json'))[0][3]
print('max difference',max(abs(u-v)for u,v in zip(orig,z[0])))
for key,x in zip(['full','incoherent','positive'],z):
    v=[(b-a)/(.2*run.speed(4))for a,b in zip(x,x[1:])]
    print(key,min(v),max(v),sum(abs(t)>=1 for t in v))
