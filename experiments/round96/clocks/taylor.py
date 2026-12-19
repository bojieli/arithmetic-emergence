from run import *
import ast
def acquire(only=None):
 verify()
 for line in Path('derivative.sha256').read_text().splitlines():
  h,p=line.split();assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
 launch.remote=launch.remote.replace(Path('force.cu').read_text(),Path('taylor.cu').read_text())
 # Only the log of vacuum tuning, recorded before each drive pair, supplies inputs.
 records={int(t.split()[0]):ast.literal_eval(t.split(' ',1)[1]) for t in Path('acquisition.log').read_text().splitlines()}
 for s in settings():
  if only is not None and s['index']!=only:continue
  last=records[s['index']][-1]
  a,b=[design(r,q) for r,q in enumerate(last['q'],1)]
  c=dict(s,**a,q2=b['q'],v2=b['speed'],previous2=b['previous'],cell2=b['cell'],i=s['index']+500,j=s['strength'])
  v=read(dict(c,i=last['i']))
  assert max(abs(slope(z['w'])-q) for z,q in zip(v,last['v']))<1.e-12
  launch.run(c)
if __name__=='__main__':acquire(int(sys.argv[1]) if len(sys.argv)>1 else None)
