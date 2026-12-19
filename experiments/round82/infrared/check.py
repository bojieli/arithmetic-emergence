import tempfile,subprocess,json
from pathlib import Path
with tempfile.TemporaryDirectory() as d:
 p=d+'/parity'
 subprocess.run(['c++','-O3','-std=c++17','parity.cpp','-o',p],check=True)
 lines=subprocess.check_output([p],text=True).splitlines()
ref=json.loads(Path('spectrum.json').read_text())
out=[]
for l in lines:
 n,ppm,g,d=map(float,l.split())
 r=next(r for r in ref if r['ppm']==ppm and r['N']==n)
 e=g/r['peak'][2]-1
 out.append(dict(N=int(n),ppm=int(ppm),gain=g,mean=d,err=e))
 print(l,e)
Path('check.json').write_text(json.dumps(out,indent=1))
