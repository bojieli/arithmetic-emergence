from run import *
def acquire(index=None):
 verify()
 for line in Path('overlap.sha256').read_text().splitlines():
  digest,path=line.split();assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest
 scope=vars(launch).copy()
 scope['remote']=launch.remote.replace(Path('force.cu').read_text(),Path('overlap.cu').read_text())
 body=Path('launch.py').read_text().split('def run(c):')[1].split('if __name__')[0]
 exec('def run(c):'+body.replace("c['steps']//8+1","c['steps']+1"),scope)
 for i in [*range(8),*range(12,18),*range(8,12)]:
  if index is not None and i!=index:continue
  c=settings()[i]
  for k,g in enumerate([.001,0.]):scope['run'](dict(c,i=400+i*2+k,gamma=g,j=0))
if __name__=='__main__':acquire(int(sys.argv[1]) if len(sys.argv)>1 else None)
