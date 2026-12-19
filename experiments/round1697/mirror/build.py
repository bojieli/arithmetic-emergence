from pathlib import Path
for f in ['coupling.cu','analyze.py','jobs.py','fetch.py','launch.py']:
 s=(Path('../../round1681/orientation')/f).read_text().replace('ae1681','ae1697').replace('ae1676','ae1692')
 if f=='coupling.cu':
  assert 'angle=c*M_PI/8' in s
  s=s.replace('angle=c*M_PI/8','angle=-c*M_PI/8')
 if f=='analyze.py':
  s=s.replace('beta=i*np.pi','beta=-i*np.pi').replace('angle=22.5*i','angle=-22.5*i').replace('ae1668','ae1681').replace('b[:,3,5:]','b[:,0,5:]')
 Path(f).write_text(s)
