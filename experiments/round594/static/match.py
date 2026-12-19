from width import *
import width
src=Path('width.py').read_text().split('def trial(job):')[1].split('jobs=[')[0]
exec('def trial(job):'+src.replace("'2100'","'50000'").replace("name=file","name='long_'+file"))
jobs=[(f,m,e,1,.05,450) for f in ('a','b') for m in ('native','equil') for e in [.0002,-.0002]]
if len(sys.argv)>1:
 for job in jobs[:2]+jobs[-2:]:prepare(*job[:3])
else:
 with ThreadPoolExecutor(4) as p:list(p.map(trial,jobs))
