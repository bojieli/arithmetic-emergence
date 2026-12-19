from run import *
def acquire(index=None):
 verify()
 for line in Path('variation.sha256').read_text().splitlines():
  digest,path=line.split();assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest
 scope=vars(launch).copy()
 scope['remote']=launch.remote.replace(Path('force.cu').read_text(),Path('variation.cu').read_text())
 body=Path('launch.py').read_text().split('def run(c):')[1].split('if __name__')[0]
 exec('def run(c):'+body.replace("c['steps']//8+1","c['steps']+1"),scope)
 for c in settings():
  if index is not None and c['index']!=index:continue
  scope['run'](dict(c,i=300+c['index'],gamma=.001,j=c['strength']))
if __name__=='__main__':acquire(int(sys.argv[1]) if len(sys.argv)>1 else None)
