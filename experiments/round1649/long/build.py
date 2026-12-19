from pathlib import Path
base=Path('../../round1642/amplitude')
for f in ['jobs.py','launch.py','fetch.py','coupling.cu','analyze.py']:
 s=(base/f).read_text().replace('ae1642','ae1649').replace('ae1637','ae1647').replace('T=9600','T=19200').replace('shape=(19201','shape=(38401')
 if f=='analyze.py':
  s=s.replace(' rows=[]',''' ref=Path('../ae1642')/Path(name).name
 b=np.memmap(ref,dtype='<f8',mode='r',shape=(19201,5,388))
 assert hashlib.sha256(b).hexdigest()==json.loads(ref.with_suffix('.out').read_text())['sha256']
 rows=[]''').replace('dict(eps=lam','dict(prefix=float(abs(u[:19201,5:]-b[:,i,5:]).max()),eps=lam')
 Path(f).write_text(s)
