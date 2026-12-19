from run import *
import ast
def matched():
 if Path('results.json').exists():return [o['case'] for o in json.loads(Path('results.json').read_text())['rows'][:12]]
 records={int(z.split()[0]):ast.literal_eval(z.split(' ',1)[1]) for z in Path('acquisition.log').read_text().splitlines()}
 out=[]
 for s in settings()[:12]:
  x=records[s['index']][-1]
  a,b=[design(r,q) for r,q in enumerate(x['q'],1)]
  out.append(dict(s,**a,q2=b['q'],v2=b['speed'],previous2=b['previous'],cell2=b['cell'],i=x['i']))
 return out
def repeats(config):
 for c in config[4:6]:
  for idx,amp in enumerate([.015,-.075]):
   yield dict(c,amp=amp,i=300+(c['index']-4)*20+idx*10)
def generate():
 verify()
 for line in Path('interference.sha256').read_text().splitlines():
  h,p=line.split();assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
 rows=matched()
 for c in repeats(rows):
  for i,sign in enumerate([0,1,-1]):launch.run(dict(c,i=c['i']+i,j=sign*c['strength']))
 launch.remote=launch.remote.replace(Path('force.cu').read_text(),Path('taylor.cu').read_text())
 for c in rows:launch.run(dict(c,i=500+c['index'],j=c['strength']))
if __name__=='__main__':generate()
