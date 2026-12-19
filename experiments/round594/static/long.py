from width import *
import width
src=Path('width.py').read_text().split('def trial(job):')[1].split('jobs=[')[0]
exec('def trial(job):'+src.replace("'2100'","'50000'").replace("name=file","name='long_'+file"))
jobs=[('mixed',mode,e,1,dt,450) for mode,dt in [('equil',.1),('equil',.05),('native',.1)] for e in [.0002,-.0002]]
if len(sys.argv)>1:
 for job in jobs[:2]+jobs[-2:]:prepare(*job[:3])
else:
 with ThreadPoolExecutor(4) as p:list(p.map(trial,jobs))
