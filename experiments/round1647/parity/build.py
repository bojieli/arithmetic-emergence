from pathlib import Path
base=Path('../../round1642/amplitude')
for f in ['jobs.py','launch.py','fetch.py','coupling.cu','analyze.py','score.py']:
 s=(base/f).read_text().replace('ae1642','ae1647').replace('ae1637','ae1645').replace('eps=.01*(1<<c)','eps=-.01*(1<<c)').replace('[0.,.01,.02,.04,.08]','[0.,-.01,-.02,-.04,-.08]')
 if f=='analyze.py':
  s=s.replace(' rows=[]',''' ref=Path('../ae1642')/Path(name).name
 b=np.memmap(ref,dtype='<f8',mode='r',shape=shape)
 assert hashlib.sha256(b).hexdigest()==json.loads(ref.with_suffix('.out').read_text())['sha256']
 assert np.array_equal(a[:,0],b[:,0])
 rows=[]''')
 Path(f).write_text(s)
