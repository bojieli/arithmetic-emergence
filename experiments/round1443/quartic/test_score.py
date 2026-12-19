from pathlib import Path
import os,tempfile,json,subprocess,sys,csv
import score
for b in (-.02,.02):
 for power in range(1,5):
  def q(a):return b*(a**power-(-a)**power)/(2*a)+b*b*(a**power+(-a)**power)/(2*a*a)
  assert abs(score.quartic(q(.002),q(.01))-b**power)<1e-16
src=next(Path('../../round1428/boundary/results').glob('*/1.75_1_0.125_448_1_3101.out'))
with tempfile.TemporaryDirectory() as folder:
 root=Path(folder)/'results'/'fixture'
 root.mkdir(parents=True)
 for j in (1,2):
  obj=json.loads(src.read_text())
  for r in obj['rows']+obj['tests']:
   r.update(width=478,seed=3301)
   if j==2 and abs(r.get('pulse',0))==.002:r['pulse']*=5
  obj['sha256']=str(j)
  (root/f'1.75_1_0.125_478_{j}_3301.out').write_text(json.dumps(obj))
 subprocess.run([sys.executable,str(Path('score.py').resolve())],cwd=folder,check=True,stdout=subprocess.DEVNULL)
 rows=list(csv.DictReader(open(Path(folder)/'paired.csv')))
 assert len(rows)==2 and all(abs(float(r['small'])-float(r['quartic']))<1e-14 for r in rows)
print('polynomial and paired scoring fixtures passed')
