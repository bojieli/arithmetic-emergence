from pathlib import Path
base=Path('../../round1642/amplitude')
for f in ['jobs.py','launch.py','fetch.py','coupling.cu','analyze.py','score.py']:
 s=(base/f).read_text().replace('ae1642','ae1655').replace('ae1637','ae1652')
 if f=='coupling.cu':
  s=s.replace('eps=.01*(1<<c);','eps=.04;').replace('=x[z]+eps*G*dis','=x[z]+(c==1?0.:eps)*G*dis').replace('=p[z]+eps*G*vel','=p[z]+(c==0?0.:c==2?-eps:eps)*G*vel')
 if f in ('analyze.py','score.py'):
  s=s.replace('[0.,.01,.02,.04,.08]','[0,1,2,3,4]').replace('eps=lam','arm=lam').replace("['eps']","['arm']")
 if f=='analyze.py':
  s=s.replace(' rows=[]',''' ref=Path('../ae1642')/Path(name).name
 b=np.memmap(ref,dtype='<f8',mode='r',shape=shape)
 assert hashlib.sha256(b).hexdigest()==json.loads(ref.with_suffix('.out').read_text())['sha256']
 assert np.array_equal(a[:,0],b[:,0]) and np.array_equal(a[:,4],b[:,3])
 for i,j in [(0,2),(1,3),(1,4)]:assert np.array_equal(a[0,i,13:],a[0,j,13:])
 rows=[]''')
 Path(f).write_text(s)
