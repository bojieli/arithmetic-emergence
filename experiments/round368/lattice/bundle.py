import tarfile,hashlib,json,sys
from pathlib import Path
files=[]
def include(p):files.append(Path(p))
for ext in ['.cu','.py','.md','.sh','.time','.log']:
 for p in Path('.').glob('*'+ext):
  if p.name in ('queue.sh','follow.sh','general.py','stats.py','sim.cu','first.log'):continue
  include(p)
for p in Path('.').glob('*.json'):
 if 'args' not in json.loads(p.read_text()):continue
 include(p);include(p.with_suffix('.txt'))
for p in Path('.').glob('profile*.bin'):include(p)
for p in Path('.').glob('*.csv'):include(p)
for p in ['cpu.txt','protocol.sha256','points.sha256','hold.sha256']:include(p)
files.sort()
Path('manifest.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p)+'\n' for p in files));include('manifest.sha256')
with tarfile.open('/tmp/r368-lattice.tar.gz','w:gz',compresslevel=4) as out:
 for p in files:out.add(p,arcname='lattice/'+p.name)
print('files',len(files))
