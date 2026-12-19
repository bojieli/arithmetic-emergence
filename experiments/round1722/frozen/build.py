from pathlib import Path
import hashlib
digest=hashlib.sha256(Path('template.bin').read_bytes()).hexdigest()
base=Path('../../round1719/state')
s=(base/'remote.py').read_text()
s=s.replace('   P,U,V=phase,A,B',f"""   path=Path('/dev/shm/ae1722/{digest}')
   assert hashlib.sha256(path.read_bytes()).hexdigest()==path.name
   P,U,V=np.memmap(path,dtype='<f8',shape=(2,3,38337,2),mode='r')[int(site=='sensor')]""")
s=s.replace('def sample(name):',"""run=int(Path.cwd().name[2:])
def sample(name):""")
s=s.replace('  valid=row',"""  if run!=1676:
   radius=h if site=='core' else 10.
   center=([13695,14260] if run!=1710 else [13412.5,13977.5])[int(i>2)]
   wave=incident(T,radius,576,center)
   if run!=1707:wave=incident(T,radius,576,12000)-wave
   t=T+[0,.02,-.02,.02,-.02][i]*wave
  valid=row""")
Path('remote.py').write_text(s)
s=(base/'sync.py').read_text().replace("[('1676','late')]","[('1676','late'),('1692','pair'),('1707','isolated'),('1710','quarter')]")
Path('sync.py').write_text(s)
Path('monitor.py').write_text((base/'monitor.py').read_text().replace('>=24','>=96').replace('timeout=200','timeout=600'))
