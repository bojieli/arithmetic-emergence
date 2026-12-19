import numpy as np,base64,json,sys,csv,subprocess,tempfile
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp)
 cwd=root/'round1450/interference'
 t=np.arange(30001)*.5
 for run,folder,angles in [('1369','seeded',[0,180,90,270]),('1451','diagonal',[45,225,135,315])]:
  src=root/('round'+run)/folder/'results/fixture'
  dst=cwd/'results'/run/'fixture'
  for p in (src,dst):p.mkdir(exist_ok=True,parents=True)
  for j,a in enumerate(np.deg2rad(angles)):
   name=f'1.25_1_0.125_{j}_1_158.out'
   y=.001*np.sin(.0009*t)*np.cos(a)+.002*np.sin(.0023*t)*np.sin(a)+.0004*np.sin(.0001*t)
   q=np.stack([1+y,2*(1-y)],axis=1)
   rows=[dict(stop=n,eps=e,noise=1e-6,drift=float(abs(y[:2*n+1]).max())) for e in (0,.006) for n in (4800,7500,15000)]
   (src/name).write_text(json.dumps(dict(rows=rows)))
   (dst/name).write_text(json.dumps(base64.b64encode(q.astype('<f8').tobytes()).decode()))
 for _ in range(2):subprocess.run([sys.executable,str(Path('score.py').resolve())],cwd=cwd,check=True,stdout=subprocess.DEVNULL)
 rows=list(csv.DictReader(open(cwd/'summary.csv')))
 assert len(rows)==6 and all(float(r['odd'])<1e-10 and float(r['relative'])<1e-10 and int(r['correct'])==4 for r in rows)
 print('signed first harmonic, forecast reuse and 24 verdicts passed')
