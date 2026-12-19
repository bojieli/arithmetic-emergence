from width import *
src=Path('width.py').read_text().split('def trial(job):')[1].split('jobs=[')[0]
exec('def trial(job):'+src.replace("'2100'","'50000'").replace("'./test'","'./verify'").replace("name=file","name='verify_'+file"))
jobs=[('mixed','equil',e,1,dt,450) for dt in [.15,.025] for e in [.0002,-.0002]]
with ThreadPoolExecutor(4) as p:list(p.map(trial,jobs))
