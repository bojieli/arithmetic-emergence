import numpy as np,base64,json,sys,csv,subprocess,tempfile
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp)
 cwd=root/'round1493/harmonics'
 cwd.mkdir(parents=True)
 t=np.arange(30001)*.5
 for run,folder,angles in [('1369','seeded',[0,180,90,270]),('1451','diagonal',[45,225,135,315]),('1494','midpoints',[22.5,202.5,112.5,292.5])]:
  src=root/('round'+run)/folder/'results/fixture'
  dst=(cwd/'results' if run=='1494' else root/'round1450/interference/results'/run)/'fixture'
  for p in (src,dst):p.mkdir(exist_ok=True,parents=True)
  for j,a in enumerate(np.deg2rad(angles)):
   name=f'1.25_1_0.125_{j}_1_158.out'
   y=.001*np.sin(.0009*t)*np.cos(a)+.002*np.sin(.0023*t)*np.sin(a)+.0004*np.sin(.0001*t)
   y+=.0005*np.sin(.0004*t)*np.cos(2*a)+.0007*np.sin(.0006*t)*np.sin(3*a)
   q=np.stack([1+y,2*(1-y)],axis=1)
   rows=[dict(stop=n,eps=e,noise=1e-6,drift=float(abs(y[:2*n+1]).max())) for e in (0,.006) for n in (4800,7500,15000)]
   (src/name).write_text(json.dumps(dict(rows=rows)))
   (dst/name).write_text(json.dumps(base64.b64encode(q.astype('<f8').tobytes()).decode()))
 for _ in range(2):subprocess.run([sys.executable,str(Path('score.py').resolve())],cwd=cwd,check=True,stdout=subprocess.DEVNULL)
 rows=list(csv.DictReader(open(cwd/'summary.csv')))
 assert len(rows)==18 and all(float(r['odd'])>.01 for r in rows if r['order']=='1')
 rows=[r for r in rows if r['order']=='3']
 assert len(rows)==6 and all(float(r['odd'])<1e-10 and float(r['relative'])<1e-10 and int(r['correct'])==4 for r in rows)
 p=next((cwd/'forecasts').glob('*.bin'))
 p.write_bytes(b'invalid')
 test=subprocess.run([sys.executable,str(Path('score.py').resolve())],cwd=cwd,capture_output=True)
 assert test.returncode and b'AssertionError' in test.stderr
 print('Signed third harmonic, 24 verdicts, forecast reuse and corruption detection passed')
