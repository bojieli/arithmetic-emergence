import subprocess,tempfile,json,csv,sys
from pathlib import Path
source=next(Path('../../round1397/projection/results').glob('*/1.25_1_0.125_3_32_158.out'))
with tempfile.TemporaryDirectory() as tmp:
 d=Path(tmp)/'results'/'fixture'
 d.mkdir(parents=True)
 data=json.loads(source.read_text())
 data.update(ratio=.5,frequency=.01)
 for j,x in enumerate(data['rows']):
  x.update(seed=3201,component=['zero','full','full','perpendicular','perpendicular'][j//8],eps=[0,.006,-.006,.006,-.006][j//8],combined=j//8!=2,fullOdd=.08,perpOdd=.02,fullEven=.04,perpEven=.01)
  for k in ['parOdd','parEven','oddResidual','evenResidual']:x.pop(k,None)
 (d/'1.25_1_0.125_3_32_3201.out').write_text(json.dumps(data))
 subprocess.run([sys.executable,str(Path('score.py').resolve())],cwd=tmp,check=True,stdout=subprocess.DEVNULL)
 rows=list(csv.DictReader(open(Path(tmp)/'paired.csv')))
 assert len(rows)==2 and all([r[k] for k in ['full','perpendicular','smaller']]==['False','True','True'] for r in rows)
print('paired summary fixture passed')
