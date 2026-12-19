from pathlib import Path
base=Path('../../round1642/amplitude')
for f in ['jobs.py','launch.py','fetch.py','score.py','analyze.py']:
 s=(base/f).read_text().replace('ae1642','ae1643').replace('ae1637','ae1642').replace('[0.,.01,.02,.04,.08]','[0,1,2,3,4]').replace('eps','arm')
 if f=='analyze.py':
  s=s.replace('starm','steps').replace(' rows=[]',''' ref=Path('../ae1642')/Path(name).name
 b=np.memmap(ref,dtype='<f8',mode='r',shape=shape)
 assert hashlib.sha256(b).hexdigest()==json.loads(ref.with_suffix('.out').read_text())['sha256']
 assert np.array_equal(a[:,0],b[:,1])
 rows=[]''')
 Path(f).write_text(s)
s=(base/'coupling.cu').read_text()
r=Path('../../round1637/width/coupling.cu').read_text()
s=s[:s.index('   double eps=0;')]+r[r.index('   double D=12/sqrt'):r.index(' double *a,*v;')].replace('.006*G','.01*G')+s[s.index(' double *a,*v;'):]
Path('coupling.cu').write_text(s)
